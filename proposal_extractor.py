#!/usr/bin/env python3
"""
Prototype: Fetch GitHub issues + comments and extract proposal-like statements via an LLM.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


def http_get_json(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read().decode("utf-8")
            return json.loads(data), resp.headers
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} for {url}: {body}") from e


def http_post_json(url, payload, headers=None):
    data = json.dumps(payload).encode("utf-8")
    headers = headers or {}
    headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} for {url}: {body}") from e


def parse_next_link(link_header):
    if not link_header:
        return None
    for part in link_header.split(","):
        section = part.strip()
        if 'rel="next"' in section:
            match = re.search(r"<([^>]+)>", section)
            return match.group(1) if match else None
    return None


def github_get_all(url, token=None):
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    results = []
    next_url = url
    while next_url:
        data, hdrs = http_get_json(next_url, headers=headers)
        if isinstance(data, list):
            results.extend(data)
        else:
            return data
        next_url = parse_next_link(hdrs.get("Link"))
        if next_url:
            time.sleep(0.2)
    return results


def build_issue_text(issue, comments):
    parts = []
    parts.append(f"Issue: {issue.get('title','').strip()}\nLink: {issue.get('html_url','')}\n")
    body = issue.get("body") or ""
    parts.append("Issue body:\n" + body.strip() + "\n")
    parts.append("Comments:")
    for c in comments:
        author = c.get("user", {}).get("login", "unknown")
        created = c.get("created_at", "")
        link = c.get("html_url", "")
        text = (c.get("body") or "").strip()
        parts.append(f"- @ {author} | {created} | {link}\n{text}\n")
    full = "\n".join(parts).strip()
    # Basic truncation to keep payload small for a prototype
    max_chars = 12000
    if len(full) > max_chars:
        full = full[:max_chars] + "\n[TRUNCATED]"
    return full


def llm_extract_statements(text, issue_url, llm_url, llm_key, model):
    system_prompt = (
        "You extract verbatim proposal-like sentences from issue threads. "
        "Do not summarize or infer. Only quote exact sentences from the input text."
    )
    user_prompt = (
        "From the input, return ONLY a JSON array of objects with fields: "
        "quote, author, link. The quote must be a verbatim sentence that proposes a "
        "future plan, design, constraint, or assumption. If none, return [] and nothing else.\n\n"
        f"Issue link: {issue_url}\n\n"
        "INPUT:\n"
        f"{text}"
    )

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.0,
    }

    headers = {}
    if llm_key:
        headers["Authorization"] = f"Bearer {llm_key}"

    data = http_post_json(llm_url, payload, headers=headers)

    # OpenAI-style response parsing
    content = None
    if isinstance(data, dict):
        choices = data.get("choices") or []
        if choices:
            content = choices[0].get("message", {}).get("content")
    if not content:
        return []

    content = content.strip()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        # fallback: try to extract JSON array from response
        match = re.search(r"\[.*\]", content, re.S)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return []
    return []


def main():
    parser = argparse.ArgumentParser(description="Extract proposal-like statements from GitHub issues.")
    parser.add_argument("repo", help="GitHub repo in owner/name format")
    parser.add_argument("--state", default="all", choices=["open", "closed", "all"])
    parser.add_argument("--max-issues", type=int, default=50)
    args = parser.parse_args()

    token = os.getenv("GITHUB_TOKEN")
    llm_url = os.getenv("LLM_URL", "https://api.openai.com/v1/chat/completions")
    llm_key = os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")

    if not llm_key:
        print("Missing LLM_API_KEY (or OPENAI_API_KEY).", file=sys.stderr)
        sys.exit(2)

    owner, name = args.repo.split("/", 1)
    base = f"https://api.github.com/repos/{owner}/{name}"

    issues_url = f"{base}/issues?state={args.state}&per_page=100"
    issues = github_get_all(issues_url, token=token)

    # Filter out pull requests and limit
    filtered = [i for i in issues if "pull_request" not in i][: args.max_issues]

    out_lines = []
    for issue in filtered:
        issue_number = issue.get("number")
        issue_title = issue.get("title", "").strip()
        issue_url = issue.get("html_url", "")
        comments_url = issue.get("comments_url")
        comments = github_get_all(comments_url, token=token) if comments_url else []

        text = build_issue_text(issue, comments)
        statements = llm_extract_statements(text, issue_url, llm_url, llm_key, model)

        out_lines.append(f"## Issue #{issue_number}: {issue_title}")
        if statements:
            out_lines.append("- Proposed plan (unresolved):")
            for s in statements:
                quote = (s.get("quote") or "").strip()
                author = (s.get("author") or "unknown").strip()
                link = (s.get("link") or "").strip()
                if not quote:
                    continue
                out_lines.append(f"  > \"{quote}\"")
                out_lines.append(f"  — @{author}, {link}")
        else:
            out_lines.append("- Proposed plan (unresolved):")
            out_lines.append("  > \"[none found]\"")
        out_lines.append("")

    sys.stdout.write("\n".join(out_lines).rstrip() + "\n")


if __name__ == "__main__":
    main()
