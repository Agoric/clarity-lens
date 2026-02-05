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
from datetime import datetime, timezone


def http_get_json(url, headers=None, max_retries=6):
    headers = headers or {}
    attempt = 0
    while True:
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req) as resp:
                data = resp.read().decode("utf-8")
                return json.loads(data), resp.headers
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            if e.code in (429, 403) and attempt < max_retries:
                retry_after = e.headers.get("Retry-After")
                reset = e.headers.get("X-RateLimit-Reset")
                wait = None
                if retry_after:
                    try:
                        wait = int(retry_after)
                    except ValueError:
                        wait = None
                if wait is None and reset:
                    try:
                        reset_ts = int(reset)
                        now_ts = int(time.time())
                        wait = max(1, reset_ts - now_ts)
                    except ValueError:
                        wait = None
                if wait is None:
                    wait = min(60, 2 ** attempt + 1)
                print(f"Rate limit hit. Waiting {wait}s before retrying...", file=sys.stdout)
                time.sleep(wait)
                attempt += 1
                continue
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
        "You extract verbatim proposal-like sentences from GitHub issue discussions. "
        "You are precise and conservative. You never summarize, rephrase, or infer intent."
    )
    user_prompt = (
        "From the INPUT below, return ONLY a JSON array of objects. "
        "Each object MUST have exactly these fields: quote, author, link.\n\n"
        "Selection rules:\n"
        "- The quote must be an exact sentence copied verbatim from the INPUT text.\n"
        "- The sentence must propose a future plan, design direction, architectural choice, "
        "constraint, or assumption about the system.\n"
        "- Include proposals even if they are debated or unresolved.\n"
        "- Do NOT include statements of fact, past decisions, or implementation details.\n"
        "- Do NOT infer acceptance or rejection.\n"
        "- If no sentences qualify, return [] and nothing else.\n\n"
        f"Issue link: {issue_url}\n\n"
        "INPUT:\n"
        f"{text}"
    )

    is_anthropic = "anthropic.com" in llm_url
    headers = {}
    payload = {}

    if is_anthropic:
        payload = {
            "model": model,
            "max_tokens": 1200,
            "temperature": 0.0,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        if llm_key:
            headers["x-api-key"] = llm_key
        headers["anthropic-version"] = "2023-06-01"
    else:
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.0,
        }
        if llm_key:
            headers["Authorization"] = f"Bearer {llm_key}"

    data = http_post_json(llm_url, payload, headers=headers)

    # Response parsing
    content = None
    if isinstance(data, dict):
        if is_anthropic:
            blocks = data.get("content") or []
            if blocks:
                content = blocks[0].get("text")
        else:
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


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=True)


def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def fetch_phase(repo, state, max_issues, out_dir, token):
    owner, name = repo.split("/", 1)
    base = f"https://api.github.com/repos/{owner}/{name}"

    print(f"Fetching issue index for {repo}...", file=sys.stdout)
    issues_url = f"{base}/issues?state={state}&per_page=100"
    issues = github_get_all(issues_url, token=token)

    filtered = [i for i in issues if "pull_request" not in i][: max_issues]
    index = {
        "repo": repo,
        "state": state,
        "max_issues": max_issues,
        "generated_at": utc_now(),
        "issues": [
            {
                "number": i.get("number"),
                "title": i.get("title", "").strip(),
                "html_url": i.get("html_url", ""),
                "api_url": i.get("url", ""),
                "comments_url": i.get("comments_url", ""),
            }
            for i in filtered
        ],
    }

    ensure_dir(out_dir)
    gh_dir = os.path.join(out_dir, "gh")
    ensure_dir(gh_dir)

    index_path = os.path.join(out_dir, "index.json")
    write_json(index_path, index)
    print(f"Wrote index: {index_path}", file=sys.stdout)

    total = len(filtered)
    for idx, issue in enumerate(filtered, start=1):
        number = issue.get("number")
        issue_path = os.path.join(gh_dir, f"issue_{number}.json")
        comments_path = os.path.join(gh_dir, f"issue_{number}_comments.json")

        issue_exists = os.path.exists(issue_path)
        comments_exists = os.path.exists(comments_path)
        if issue_exists and comments_exists:
            print(f"[{idx}/{total}] Issue #{number}: cached, skipping.", file=sys.stdout)
            continue

        print(f"[{idx}/{total}] Fetching Issue #{number}...", file=sys.stdout)
        if not issue_exists:
            write_json(issue_path, issue)
        if not comments_exists:
            comments_url = issue.get("comments_url")
            comments = github_get_all(comments_url, token=token) if comments_url else []
            write_json(comments_path, comments)

    print("Fetch phase complete.", file=sys.stdout)


def extract_phase(repo, out_dir, llm_url, llm_key, model):
    index_path = os.path.join(out_dir, "index.json")
    if not os.path.exists(index_path):
        print(f"Missing index file: {index_path}", file=sys.stderr)
        sys.exit(2)

    index = read_json(index_path)
    if index.get("repo") != repo:
        print(
            f"Warning: index repo {index.get('repo')} does not match {repo}.",
            file=sys.stdout,
        )

    gh_dir = os.path.join(out_dir, "gh")
    llm_dir = os.path.join(out_dir, "llm")
    ensure_dir(llm_dir)

    issues = index.get("issues") or []
    total = len(issues)
    report_lines = []
    report_json = {
        "repo": repo,
        "generated_at": utc_now(),
        "issues": [],
    }

    for idx, issue_meta in enumerate(issues, start=1):
        number = issue_meta.get("number")
        title = issue_meta.get("title", "")
        issue_url = issue_meta.get("html_url", "")
        issue_path = os.path.join(gh_dir, f"issue_{number}.json")
        comments_path = os.path.join(gh_dir, f"issue_{number}_comments.json")
        out_path = os.path.join(llm_dir, f"issue_{number}_statements.json")
        input_path = os.path.join(llm_dir, f"issue_{number}_input.txt")

        if os.path.exists(out_path):
            print(f"[{idx}/{total}] Issue #{number}: cached, skipping.", file=sys.stdout)
            statements = read_json(out_path)
        else:
            print(f"[{idx}/{total}] Extracting Issue #{number}...", file=sys.stdout)
            if not os.path.exists(issue_path):
                print(f"Missing issue data for #{number}: {issue_path}", file=sys.stderr)
                continue
            if not os.path.exists(comments_path):
                print(f"Missing comments data for #{number}: {comments_path}", file=sys.stderr)
                continue

            issue = read_json(issue_path)
            comments = read_json(comments_path)

            text = build_issue_text(issue, comments)
            with open(input_path, "w", encoding="utf-8") as f:
                f.write(text)

            statements = llm_extract_statements(text, issue_url, llm_url, llm_key, model)
            write_json(out_path, statements)

        report_lines.append(f"## Issue #{number}: {title}")
        report_lines.append("- Proposed plan (unresolved):")
        if statements:
            for s in statements:
                quote = (s.get("quote") or "").strip()
                author = (s.get("author") or "unknown").strip()
                link = (s.get("link") or "").strip()
                if not quote:
                    continue
                report_lines.append(f"  > \"{quote}\"")
                report_lines.append(f"  — @{author}, {link}")
        else:
            report_lines.append("  > \"[none found]\"")
        report_lines.append("")

        report_json["issues"].append(
            {
                "number": number,
                "title": title,
                "html_url": issue_url,
                "statements": statements or [],
            }
        )

    report_path = os.path.join(out_dir, "report.md")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines).rstrip() + "\n")

    report_json_path = os.path.join(out_dir, "report.json")
    write_json(report_json_path, report_json)

    print(f"Wrote report: {report_path}", file=sys.stdout)
    print(f"Wrote report JSON: {report_json_path}", file=sys.stdout)
    print("Extract phase complete.", file=sys.stdout)


def main():
    parser = argparse.ArgumentParser(description="Extract proposal-like statements from GitHub issues.")
    parser.add_argument("repo", help="GitHub repo in owner/name format")
    parser.add_argument("--state", default="open", choices=["open", "closed", "all"])
    parser.add_argument("--max-issues", type=int, default=50)
    parser.add_argument(
        "--phase",
        required=True,
        choices=["fetch", "extract"],
        help="Which phase to run: fetch GitHub data or extract with LLM",
    )
    parser.add_argument("--out-dir", default="data", help="Output directory for cached data")
    args = parser.parse_args()

    token = os.getenv("GITHUB_TOKEN")
    llm_url = os.getenv("LLM_URL", "https://api.anthropic.com/v1/messages")
    llm_key = (
        os.getenv("LLM_API_KEY")
        or os.getenv("ANTHROPIC_API_KEY")
        or os.getenv("OPENAI_API_KEY")
    )
    model = os.getenv("LLM_MODEL", "claude-haiku-4-5")

    if args.phase == "fetch":
        fetch_phase(args.repo, args.state, args.max_issues, args.out_dir, token)
        return

    if not llm_key:
        print("Missing LLM_API_KEY (or ANTHROPIC_API_KEY / OPENAI_API_KEY).", file=sys.stderr)
        sys.exit(2)
    extract_phase(args.repo, args.out_dir, llm_url, llm_key, model)


if __name__ == "__main__":
    main()
