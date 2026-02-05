## Issue #12391: ymax-planner initial vstorage scans are probably not pagination-compatible
- Proposed plan (unresolved):
  > "when the list of children no longer fits in a single RPC response, it will be necessary to make followup requests for acquiring them all."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/12391

## Issue #12381: Make the repo agent friendly
- Proposed plan (unresolved):
  > "Umbrella issue for work to make the repo work well with coding agents."
  — @Issue #12381, https://github.com/Agoric/agoric-sdk/issues/12381
  > "We can be more productive with them if they have the right tooling and context."
  — @Issue #12381, https://github.com/Agoric/agoric-sdk/issues/12381

## Issue #12358: Address unresolved comments on #12330
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12346: adopt monorepo conditions=typescript pattern
- Proposed plan (unresolved):
  > "Use Node import `conditions` to pick .ts sources instead of .js build output"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12346
  > "Once we have `conditions` support in Endo, we can use them for non-build imports"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12346
  > "If we can maintain this I'm ok with conditions but I fail to see how that would work right now."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/12346#issuecomment-3791636390
  > "The only hoop is that we should disallow cross package (non relative) runtime `.ts` imports (`import type` are acceptable) to satisfy publishing requirements."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/12346#issuecomment-3791636390
  > "That means that the entrypoints (declared in `exports` or not), should be `.js`, which can themselves be importing from relative `.ts` files."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/12346#issuecomment-3791636390

## Issue #12325: ymax-planner testing should not use a real clock
- Proposed plan (unresolved):
  > "Testing should instead use artificial timers etc. to operate in a controlled and deterministic fashion."
  — @Issue #12325, https://github.com/Agoric/agoric-sdk/issues/12325

## Issue #12322: ymax-tool must be able to send an invitation for the EVM wallet handler
- Proposed plan (unresolved):
  > "ymax-tool.ts is unfortunately not flexible enough."
  — @@dckc, https://github.com/Agoric/agoric-sdk/issues/12322
  > "It has separate code for `--invitePlanner` vs `--inviteResolver`."
  — @@dckc, https://github.com/Agoric/agoric-sdk/issues/12322
  > "Bonus points for a making it flexible without sacrificing type safety."
  — @@dckc, https://github.com/Agoric/agoric-sdk/issues/12322

## Issue #12320: YC Side of EVM Handler
- Proposed plan (unresolved):
  > "Add `openPortfolioFromEVM` orchestration flow and a `publicFacet.openPortfolioFromEVM` wrapper that returns storagePath + evmHandler; flow returns `undefined`."
  — @Issue #12320, https://github.com/Agoric/agoric-sdk/issues/12320
  > "Use a provide‑pattern helper (Factory.execute with Permit2) to create the EVM account and move funds in one GMP call; reuse viem for decoding/typing and avoid eth‑sig‑util."
  — @Issue #12320, https://github.com/Agoric/agoric-sdk/issues/12320
  > "During plan execution, accept an "already queued" marker (from account creation) so the planner's `+Base -> @Base` step is awaited rather than re‑executed; caller should report "deposit from +Base already done.""
  — @Issue #12320, https://github.com/Agoric/agoric-sdk/issues/12320
  > "Put Factory.execute ABI signature in `pos-gmp.ts` alongside other ABI entries."
  — @Issue #12320, https://github.com/Agoric/agoric-sdk/issues/12320

## Issue #12315: Async-flow option to fail upgrade if replay panic
- Proposed plan (unresolved):
  > "A contract should be able to chose failing its upgrade if flows fail to replay."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12315
  > "An option to `prepareAsyncFlowTools` to enable this mode, which would cause the `allWokenP` promise to reject if any flows that were not already in a panic state are now reaching a panic state."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12315

## Issue #12309: ymax contract should accept +agoric/-agoric in place of <Deposit>/<Cash>
- Proposed plan (unresolved):
  > "Expanding those general types to include "+agoric" and "-agoric" by defining them using SupportedChain rather than AxelarChain and updating the contract accordingly (_probably including removal of LocalChainAccountRef "+agoric" from AssetPlaceRef_) would simplify the affected code."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12309

## Issue #12303: flaky jobs slack notification: Include associated PR link in Slack notification
- Proposed plan (unresolved):
  > "Enhance the detect-flaky-jobs workflow to discover and include the associated Pull Request link in the Slack notification message."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12303
  > "Use the GitHub API to find the PR associated with the workflow run's `head_sha`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12303

## Issue #12292: Expose `bankKeeper.SetDenomMetaData` to on-chain governance
- Proposed plan (unresolved):
  > "Create `MsgSetDenomMetaData` in `agoric-sdk/golang/cosmos/proto/agoric/vbank/msgs.proto`, which should be a standard Cosmos-SDK v0.50 `x/gov` proposal message."
  — @Issue #12292, https://github.com/Agoric/agoric-sdk/issues/12292
  > "Add an `authority` parameter to the constructor for `agoric-sdk/golang/x/vbank/keeper.NewKeeper`, and provide the `x/gov` authority address to it in the call to `vbank.NewKeeper` in `agoric-sdk/golang/cosmos/app.NewAgoricApp`."
  — @Issue #12292, https://github.com/Agoric/agoric-sdk/issues/12292
  > "Add `SetDenomMetaData` to the `agoric-sdk/golang/cosmos/x/vbank/types/expected_keepers.go` `BankKeeper` interface, with exactly the same type as `x/bank/keeper.SetDenomMetaData`."
  — @Issue #12292, https://github.com/Agoric/agoric-sdk/issues/12292
  > "Add `MsgSetDenomMetaData` to the `agoric-sdk/golang/cosmos/x/vbank/types/msg_server.go`, and have it verify the `authority` field matches the Keeper's authority, and make other consistency checks for the message before calling `bankKeeper.SetDenomMetaData` with the appropriate parameters."
  — @Issue #12292, https://github.com/Agoric/agoric-sdk/issues/12292

## Issue #12256: Intermittent Axelar GMP failure
- Proposed plan (unresolved):
  > "The tx should show up on the axelarscan dashboard from where information about the tx can be viewed and (if needed) gas requirement can be fulfilled to have the stuck tx proceed"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12256

## Issue #12243: Fix broken test golang/cosmos/x/swingset/keeper/msg_server_test.go TestCoreEval
- Proposed plan (unresolved):
  > "Unit test coverage for core eval should be restored."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12243

## Issue #12226: Date.now() Error in Zoe Invitation Creation
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12215: Add CI check for headroom on ymax bundles
- Proposed plan (unresolved):
  > "We probably want to know when the size get to more than 80% of the max."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12215
  > "Either: Explicit check of the bundle size (compressed), accounting for tx overhead"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12215
  > "Reduce the allowed tx size of the validator already used in CI for ymax"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12215

## Issue #12205: Support invoke mechanism in existing smart wallets
- Proposed plan (unresolved):
  > "Add a weak map store keyed on smart wallet instance as a fallback when the smart wallet state doesn't have a store."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12205

## Issue #12203: avoid duplicate `@import` JSDoc for same specifier
- Proposed plan (unresolved):
  > "We should have an eslint rule detecting and autofixing these to coalesce these imports into a single statement."
  — @Issue #12203, https://github.com/Agoric/agoric-sdk/issues/12203

## Issue #12196: Embrace relative imports of `.ts`
- Proposed plan (unresolved):
  > "We fully allow relative imports of `.ts` files inside all `agoric-sdk` packages"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "Runtime import specifiers must use the fully qualified name of the file on disk, aka with a `.ts` extensions."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "package entry points must remain `.js` files, but these files can be simple `export * from './src/entry-point.ts`;`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "`types-index.{js,d.ts}` files can be removed and their usages replaced by direct `export * from './src/types.ts`;`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "All packages must have a build step to generate `.js` and `.d.ts` files (and their source maps) for publishing."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "This build step must rewrite relative imports of `.ts` files to `.js` (see [`rewriteRelativeImportExtensions`](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-7.html#path-rewriting-for-relative-paths))."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "these files should be generated alongside the original source, and avoid any kind of `dist` folder and the `package.json` shenanigans that requires."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196
  > "The best would be to switch to the `nodenext` moduleResolution, and enable some eslint import rules, but that is mostly blocked by https://github.com/Agoric/agoric-sdk/issues/9005 and all our ambient type usages."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12196

## Issue #12194: Switch to `node:sqlite` instead of `better-sqlite3`
- Proposed plan (unresolved):
  > "Move away from `better-sqlite3` and towards the experimental `node:sqlite` API."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12194
  > "Ultimately remove a 3rd party dependency that requires a native toolchain"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12194
  > "Update swing-store and related tools."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12194
  > "Leverage https://github.com/photostructure/node-sqlite to avoid the experimental flag requirement."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12194

## Issue #12193: Prevent `install-bundle` from failing the RPC size limit
- Proposed plan (unresolved):
  > "In the interim (before bundle chunking is installed on-chain), we can employ minimisation techniques to help raise the contract size ceiling."
  — @Issue #12193, https://github.com/Agoric/agoric-sdk/issues/12193
  > "Ideally, the only loss of legibility would be for contracts whose standard `@endo/bundle-source` artifacts cross a size threshold when built without minimisation."
  — @Issue #12193, https://github.com/Agoric/agoric-sdk/issues/12193
  > "As inspired by the `@agoric/fast-usdc-deploy` and `@agoric/portfolio-deploy` bundle steps, we will employ logic to retry `bundleSource` with `esbuild --bundle --minimize-whitespace ...` when the (approximate) bundle size limit is exceeded."
  — @Issue #12193, https://github.com/Agoric/agoric-sdk/issues/12193
  > "That feature will be implemented as a Yarn patch to `@endo/bundle-source` in the relevant `agoric-sdk` workspace roots."
  — @Issue #12193, https://github.com/Agoric/agoric-sdk/issues/12193
  > "This way, the many `import ... from '@endo/bundle-source';` sites do not need to be changed, and having a separate patch can make it clear that this is a temporary workaround until we get bundle chunking."
  — @Issue #12193, https://github.com/Agoric/agoric-sdk/issues/12193

## Issue #12187: graphql-codegen patches should eventually be removed
- Proposed plan (unresolved):
  > "Patches from #12185 should be fixed once upstream issues have been resolved"
  — @gibson042, https://github.com/Agoric/agoric-sdk/issues/12187

## Issue #12186: package "orchestration" src/utils/address.js should fully conform with CAIP-10
- Proposed plan (unresolved):
  > "parseAccountId should fully conform with CAIP-10"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12186

## Issue #12163: replace types-index.d.ts with conditional exports
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12161: SwingSet demo does not run
- Proposed plan (unresolved):
  > "config.devices should be an object with named devices rather than an array"
  — @kumavis, https://github.com/Agoric/agoric-sdk/issues/12161#issuecomment-3445360526
  > "deviceEndowments should be passed as a separate parameter to buildVatController"
  — @kumavis, https://github.com/Agoric/agoric-sdk/issues/12161#issuecomment-3445360526

## Issue #12160: Investigate severed capabilities in wallet updates when using continuing invitations
- Proposed plan (unresolved):
  > "Thinking that one approach may be to change `smartWallet.js` to have `publishCurrentState` (and possibly `updateBalance`) strip out unneeded fields of the amount when it encounters a `SetAmount<InvitationDetails>` before publishing."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/12160#issuecomment-3445182102

## Issue #12159: attempt to calculate how much to withdraw from beefy on chain
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12148: A failure to make one of a set of EVM accounts wedges
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12142: Build YMax bundle in CI
- Proposed plan (unresolved):
  > "Have a CI job that builds the YMax bundle."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12142

## Issue #12141: update portfolio-contract offers to return/publish reserved keys immediately
- Proposed plan (unresolved):
  > "In the offer handler that executes a flow and returns a flow key as the result, return immediately."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12141
  > "We'll expand the scope of this to include updating offerToPublicSubscriberPaths immediately too."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/12141#issuecomment-3457412064
  > "Change it to immediate so the UI can update with the reserved portfolio ID asap."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/12141#issuecomment-3457412064

## Issue #12140: Concurrent Steps within a Flow to Maximize Speed of User Experience
- Proposed plan (unresolved):
  > "in the future, to speed up how quickly a user's request is fulfilled, we should move to doing steps concurrently where possible (other than for steps with dependencies)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12140
  > "This needs support in the contract too."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/12140#issuecomment-3427049406
  > "The UI could be updated to say so:"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/12140#issuecomment-3706353187

## Issue #12138: Chain halt: `defineDurableKind` not called for tags [asyncFlow]
- Proposed plan (unresolved):
  > "Prevents kernel panic when `processRefcounts` encounters an unknown kpid."
  — @Issue #12138, https://github.com/Agoric/agoric-sdk/issues/12138
  > "Logs such occurrences to the console for diagnostics."
  — @Issue #12138, https://github.com/Agoric/agoric-sdk/issues/12138

## Issue #12136: Github workflow to create an Endo bundle for publishing to the chain
- Proposed plan (unresolved):
  > "Add a new Github action that is only triggered."
  — @Issue #12136, https://github.com/Agoric/agoric-sdk/issues/12136
  > "It takes a package name and a script target (e.g. `portfolio-deploy`, `deploy-devnet`)"
  — @Issue #12136, https://github.com/Agoric/agoric-sdk/issues/12136
  > "It gets the same JS environment as the test jobs"
  — @Issue #12136, https://github.com/Agoric/agoric-sdk/issues/12136
  > "It runs the command in that environment, capturing all logs and the build artifacts"
  — @Issue #12136, https://github.com/Agoric/agoric-sdk/issues/12136
  > "It outputs in the job log what to do next (take the artifacts to https://cosgov.org/, etc)"
  — @Issue #12136, https://github.com/Agoric/agoric-sdk/issues/12136

## Issue #12134: Change Logic on When UI Displays Success Screen After User Submits Transaction
- Proposed plan (unresolved):
  > "User should see the success screen after submitting transaction once a flow ID is available."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12134
  > "YDS will no longer try to handle transactions/offers that don't result in a flow key."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/12134#issuecomment-3492302880
  > "The contract now publishes the flowKey in the offerResult for all but makeOpenPortfolioInvitation."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/12134#issuecomment-3492302880

## Issue #12131: respond to errors in ymax flows
- Proposed plan (unresolved):
  > "The initial design, to automatically try to unwind, doesn't work enough of the time to merit the complexity."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12131
  > "retry in 10min?"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12131
  > "suggest the user rebalance?"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12131

## Issue #12126: Planner hangs after network disconnect
- Proposed plan (unresolved):
  > "Planner detects the dead connection and either reconnects or exits so a supervisor can restart it."
  — @Issue description, https://github.com/Agoric/agoric-sdk/issues/12126
  > "Processing should resume after network returns."
  — @Issue description, https://github.com/Agoric/agoric-sdk/issues/12126

## Issue #12116: test ymax-planner against the HEAD of A3p
- Proposed plan (unresolved):
  > "Make sure a3p HEAD is up to date with ymax deployments on chain"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12116
  > "In a ymax-planner test spin up the chain and verify it works"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12116
  > "OR as part of `z:acceptance` spin up ymax-planner and test it"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12116

## Issue #12114: create+deposit user flow regressed due to single-flow
- Proposed plan (unresolved):
  > "contract: in openPortfolio, if there's a Deposit, use `executePlan` to coordinate with planner"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12114
  > "prohibit steps, since they're ignored"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12114
  > "UI: leave steps out of open portfolio offers, even in case of Deposit"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12114

## Issue #12111: perf test wrapped marshaller
- Proposed plan (unresolved):
  > "Compare against baseline `wrapRemoteMarshallerDirectSend`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12111
  > "Compare cache using Map instead of WeakMap"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12111

## Issue #12109: withOrchestration should provide wrapped marshaller to contract
- Proposed plan (unresolved):
  > "the `marshaller` provided in args to orchestration contracts when using `withOrchestration` should be a wrapped marshaller instead of the original remote board marshaller"
  — @Issue #12109, https://github.com/Agoric/agoric-sdk/issues/12109
  > "Adapt the types of `withOrchestration`"
  — @Issue #12109, https://github.com/Agoric/agoric-sdk/issues/12109
  > "Pass the wrapped marshaller created in `withOrchestration` when calling the contract function"
  — @Issue #12109, https://github.com/Agoric/agoric-sdk/issues/12109
  > "update existing orchestration contracts to no longer do their own wrapping"
  — @Issue #12109, https://github.com/Agoric/agoric-sdk/issues/12109
  > "update tests"
  — @Issue #12109, https://github.com/Agoric/agoric-sdk/issues/12109

## Issue #12108: Upgrade smart-wallet to pick up board optimization
- Proposed plan (unresolved):
  > "Add core proposal in upgrade handler, or submit a core eval"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12108

## Issue #12090: Make the Resolver settle `portfolio-contract` `TxType.IBC_FROM_REMOTE` transactions
- Proposed plan (unresolved):
  > "#12045 introduces a new `TxType.IBC_FROM_REMOTE` type in `pendingTxs`, and those should be tracked off-chain via the resolver."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12090
  > "There is not enough on-chain information to know when they have completed, since the traffic was initiated on a non-Agoric chain."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12090

## Issue #12079: make LegibleCapData available outside the SDK
- Proposed plan (unresolved):
  > "Move it to `@agoric/client-utils`."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12079
  > "That package has a build step already so write it with `.ts` syntax."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12079
  > "Consider also extending the regular `CapData` type to have a second type parameter (after `slot` type) for the type of what you get after decoding."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12079

## Issue #12077: CCTP live watcher failed intermittently while lookback succeeded
- Proposed plan (unresolved):
  > "Perhaps we should use Alchemy SDK"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/12077#issuecomment-3381263594
  > "Use `WebSocketProvider` for all chains - eliminates both the filter subscription uncertainty and polling gap risks."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/12077#issuecomment-3405813399

## Issue #12068: `endo-branch` no longer works
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12053: Ymax Create Portfolio UI - Fixes Needed
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12048: deployed EVM contracts hard to debug: not verified
- Proposed plan (unresolved):
  > ""Verifying and Publishing" the contract is something we should look into for the future when deploying contracts"
  — @frazarshad, https://github.com/Agoric/agoric-sdk/issues/12048

## Issue #12046: Zoe leaves zygote vat running when contract start fails
- Proposed plan (unresolved):
  > "Zoe should terminate the zygote that didn't fully come to life"
  — @Issue description, https://github.com/Agoric/agoric-sdk/issues/12046

## Issue #12043: Support for `Base` and `Optimism` Missing from ymax Graph
- Proposed plan (unresolved):
  > "[none found]"

## Issue #12032: UI compat with u22 (cosmos 0.50)
- Proposed plan (unresolved):
  > "On possibility is that u22 started producing trimmed base64 strings (possibly in responses), and some UI code is choking on it."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12032

## Issue #12021: Use different gas limits for different operations
- Proposed plan (unresolved):
  > "`gasEstimates.Wallet` should be split into different values for different operations on the Wallet contract."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12021
  > "It also might be the case that this value differs for different chains according to the axelar team. we also need to verify that"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12021
  > "The comments for `gasLimitEstimates` should also be updated to indicate how we have come to the decision to use these values"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12021
  > "for better usage of gas resources, we should have specific values for each operation."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12021
  > "let's please capture the tx hashes of the transactions where we got the data above."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/12021#issuecomment-3362188882
  > "This protects us from having Axelar charge us outrageous fees."
  — @abad-agoric, https://github.com/Agoric/agoric-sdk/issues/12021#issuecomment-3428365636
  > "But we need to make sure we don't make the estimates too tight."
  — @abad-agoric, https://github.com/Agoric/agoric-sdk/issues/12021#issuecomment-3428365636

## Issue #12020: Use gas estimation API instead of hardcoded gas
- Proposed plan (unresolved):
  > "Use gas estimation API for estimation of EVM -> Agoric tx fees instead of using a harcoded value"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12020
  > "we need to verify that it will be accurate for our usecases"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12020

## Issue #12018: Factory contract failures take too long to detect
- Proposed plan (unresolved):
  > "The Factory contract should emit events whenever a failure occurs."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12018
  > "These events should include failure messages that explain which contract call failed and why."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12018

## Issue #12011: move external API of portfolio-contract into portfolio-api
- Proposed plan (unresolved):
  > "Move most or all of type-guards.ts into portfolio-api, which does get published in each master push as `dev`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12011
  > "Also exported the `uusdn` denom (USDN.base in https://github.com/Agoric/agoric-sdk/pull/12075) so other packages can import that and be sure they're using the denom the contract is working with."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/12011

## Issue #12002: resolver fails to resolve pending transaction if it completes after planner startup
- Proposed plan (unresolved):
  > "The planner's search range is: From the time the pending transaction was posted on vstorage Until the latest block published on the EVM chain at the moment the planner started."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/12002

## Issue #11994: Implement and plumb IcaAccount['executeEncodedTxWithMeta']
- Proposed plan (unresolved):
  > "Implement `connection.sendWithMeta(...): Vow<{ result: Vow<Bytes>, meta: Record<string, any> }>` as part of the Network API."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11994
  > "Have the `agoric-sdk/vats/src/ibc.js` expose its sequence number in the returned `const meta = { traffic: [{ src: ['ibc', portID, channelID],  dst: ['ibc', portID, channelID], seq: sequence }] }`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11994
  > "Create a new `IcaAccountKit['account']['executeEncodedTxWithMeta']` method, using `sendWithMeta`,"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11994
  > "Use that in `CosmosOrchestrationAccountKit['executeEncodedTxWithMeta']`, postprocessing the returned `meta` to inject the CaipChainId"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11994
  > "This will take a coordinated vat upgrade to accomplish with careful attention to backward compatibility, since `vat-ibc`, `vat-network`, and `vat-orchestration` will all be affected."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11994

## Issue #11993: Consider eliding comments by default from bundles
- Proposed plan (unresolved):
  > "Elide comments `elideComments: true` option for `bundleSource` by default, especially for any code bundled by the chain software (core proposals, kernel bundles, etc.)"
  — @Issue #11993, https://github.com/Agoric/agoric-sdk/issues/11993
  > "Plumb a option into every call to `bundleSource` or change the default to true in `bundleSource` itself."
  — @Issue #11993, https://github.com/Agoric/agoric-sdk/issues/11993

## Issue #11987: ymax contract coordinates withdraws between UI and planner
- Proposed plan (unresolved):
  > "the flow from the UI just waits for the steps to be provided by the planner"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11987#issuecomment-3335807410

## Issue #11983: Reenable multichain-testing `yarn test:staking`
- Proposed plan (unresolved):
  > "When the parent issue (#11981) is solved, reenable the `yarn test:staking` part of multichain-testing CI."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11983
  > "Change `agoric-sdk/.github/workflows/multichain-e2e` back to its original form."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11983

## Issue #11982: Disable multichain-testing `yarn test:staking` temporarily
- Proposed plan (unresolved):
  > "In `agoric-sdk/.github/workflows/multichain-e2e.yml` disable the condition by adding `false &&` as well as a comment about when to reenable:"
  — @Issue #11982, https://github.com/Agoric/agoric-sdk/issues/11982

## Issue #11981: Multichain `test:staking` bundle is too large to upload
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11979: ymax-planner should differentiate planner and resolver logs
- Proposed plan (unresolved):
  > "For example, prefix `[planner]` or `[resolver]` accordingly to each log line"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11979

## Issue #11976: ymax-planner should have some indication of what version of code it's running in the logs
- Proposed plan (unresolved):
  > "For example, have ymax-planner log out the git hash would be helpful in determine what version is running"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11976

## Issue #11966: optimize ymax resolver submissions using invokeEntry rather than zoe offers
- Proposed plan (unresolved):
  > "allow resolver clients invoke the `settleTransaction` method directly."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11966
  > "When all clients have migrated, we can eliminate `invitationMakers`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11966
  > "The offer result from the `makeResolverInvitation` handler should be the `service` facet that has the `settleTransaction` method."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11966
  > "first add `invokeEntry` support, then later remove `invitationMakers` support after all the clients are up to speed"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11966#issuecomment-3342158489

## Issue #11960: Double check the denom for Aave
- Proposed plan (unresolved):
  > "This discrepancy does not exist for other chains, leading us to use `USDC A_TOKEN` addresses from this registry instead of `USDCn A_TOKEN` addresses"
  — @frazarshad, https://github.com/Agoric/agoric-sdk/issues/11960#issuecomment-3311714075

## Issue #11958: ymax-planner: resolver shows `account sequence mismatch` error when resolving multiple transactions at once
- Proposed plan (unresolved):
  > "client process keeps a sequence number"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11958#issuecomment-3312879416
  > "Retrieve the sequence number from API (query auth account - find corresponding cosmjs code)"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11958#issuecomment-3312879416
  > "Increment on each send."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11958#issuecomment-3312879416
  > "If there's any sequence number issue, retrieve again"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11958#issuecomment-3312879416

## Issue #11957: Connect Wallet
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11954: Changes to package "client-utils" are not visible without compilation
- Proposed plan (unresolved):
  > "It should instead behave more like e.g. [@agoric/orchestration](../tree/master/packages/orchestration), which is fundamentally still JS but includes .ts files in src/ for types."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11954
  > "When that's possible we could refactor `client-utils` to have 2 sides: code gen and other code, and even consider checkin the codegen in source control."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/11954#issuecomment-3795335788

## Issue #11948: Make immutable install the default
- Proposed plan (unresolved):
  > "`agd build` and possibly more mundane `yarn install` should default to an immutable lockfile, with a clear / easy process for developers to update dependencies and refresh the lockfile when needed."
  — @Issue #11948, https://github.com/Agoric/agoric-sdk/issues/11948
  > "Either using [`enableImmutableInstalls`](https://yarnpkg.com/configuration/yarnrc#enableImmutableInstalls) in `yarnrc.yml` or sprinkling a few `--immutable` for scripts that invoke `yarn install` where possible."
  — @Issue #11948, https://github.com/Agoric/agoric-sdk/issues/11948
  > "If the former, the places that do not support immutable or require changing the lockfile would need to switch to using `--no-immutable` or using `YARN_ENABLE_IMMUTABLE_INSTALLS=false`"
  — @Issue #11948, https://github.com/Agoric/agoric-sdk/issues/11948

## Issue #11945: ymax-planner: optimize blockchain scanning by sharing state across transactions
- Proposed plan (unresolved):
  > "Consider implementing one of the following optimizations: Batching: Group transactions with similar timestamps and scan once"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11945
  > "Consider implementing one of the following optimizations: Caching: Cache scan results and reuse for transactions with overlapping time windows"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11945
  > "Consider implementing one of the following optimizations: Shared State: Maintain a shared scanning context across transaction processing"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11945

## Issue #11933: Deploy Ymax Factory Contracts on Supported EVM Chains
- Proposed plan (unresolved):
  > "Deploy factory contracts on the following:"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11933
  > "Can you please update the list of where we've deployed factory contracts?"
  — @abad-agoric, https://github.com/Agoric/agoric-sdk/issues/11933#issuecomment-3383339232
  > "Ideally record the address of the contract and the date/time it was installed."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11933#issuecomment-3386244824

## Issue #11924: Track network traffic in portfolio-contract vstorage
- Proposed plan (unresolved):
  > "Orchestration API methods (like `LCA.transfer<T>(...) => PromiseVow<T>`) that can send off-chain traffic will accept an optional `progressTracker` used to track activity updates when they happen."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "The core idea is to fulfill `ProgressReport`s as they unfold, so that a client can publish the updates it needs in a timely matter, even if the final result is slow to settle."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "For Orchestration, the conventional `activity` record contains `{ traffic: Array<MetaTrafficEntry>, }`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "The portfolio flows create a fresh `progressTracker` for the `apply`, `makeAccount` (though not yet `bootstrap`) phases, and they use `reduceProgressReports` with a callback that converts `MetaTrafficEntry[]` to `pendingTxs` published in vstorage."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "The YDS is intended to retrieve the traffic metadata and query external APIs for each supported chain src/dst/non-pending seq transaction to determine the progress of that step."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "If the on-chain Orchestration operations cannot determine their `result`, (like `ICA.transfer(...)`, which tracks the endpoint and sequence number, but has no inexpensive way to detect when the acknowledgement reaches the remote chain), then a new storage node is added with an appropriate `TxType` to `pendingTxs.tx${N}`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924
  > "The off-chain Resolver is intended to fulfil these `pendingTxs`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11924

## Issue #11923: expose IBC sequence from OrchAccount.transfer() result
- Proposed plan (unresolved):
  > "sendWithMeta(packetData, opts); difference from send(...) is: it returns PromiseVow<{ result: PromiseVow<Bytes>, meta: Record<string, any> }>"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11923#issuecomment-3303993303
  > "This would enable a OrchAccount.transferWithMeta() where we'd expect { result, meta: { seq: 3, ... } }"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11923#issuecomment-3303993303
  > "stretch goal: executeEncodedTxWithMeta for things like depositForBurn"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11923#issuecomment-3303993303

## Issue #11911: Restore docker image didn't change check
- Proposed plan (unresolved):
  > "We want to make sure that agoric-sdk docker images are stable regardless of the current dirty state of the local repo."
  — @Issue #11911, https://github.com/Agoric/agoric-sdk/issues/11911
  > "Aka the build artifact should only come from inside the docker image."
  — @Issue #11911, https://github.com/Agoric/agoric-sdk/issues/11911

## Issue #11908: incorporate figma design
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11905: Resolver won't Resolve Tx from the Past
- Proposed plan (unresolved):
  > "We may need a way for it to resolve historical logs as well."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11905#issuecomment-3269696524
  > "We need to solve the lookback for:

- [ ] Axelar GMP txns
- [ ] CCTP(token transfer) to EVM chains
- [ ] CCTP(token transfer) to Noble chains"
  — @LuqiPan, https://github.com/Agoric/agoric-sdk/issues/11905#issuecomment-3271473220

## Issue #11901: Implement UI differences from figma
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11900: Posthog Feedback Tool
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11899: Add Posthog Feature Flag to Hide Optimizations from Dashboard
- Proposed plan (unresolved):
  > "Add a feature flag controlled via Posthog that will allow us to hide the "Optimizations" section from the Dashboard."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11899

## Issue #11898: spike: posthog events
- Proposed plan (unresolved):
  > "Incorporate posthog into the frontend and verify that we can post events and see them in the dashboard"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11898
  > "Implementing the actual events as specified will be done in a future issue (after spec is complete)."
  — @samsiegart, https://github.com/Agoric/agoric-sdk/issues/11898#issuecomment-3271512693

## Issue #11896: `pack and install xsnap` test fails on version bumps
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11891: Missing GMP Sender Address Verification Allows Transaction Spoofing
- Proposed plan (unresolved):
  > "The portfolio contract currently processes Axelar GMP (General Message Passing) transactions based solely on `memo` content without verifying the sender address."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11891
  > "Contract processes `receiveUpCall` from what it believes is Axelar."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11891

## Issue #11886: local-chain-account: `parseInboundTransferWatcher` fails even when no error
- Proposed plan (unresolved):
  > "If there is no error message, the input should be treated as successful."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11886

## Issue #11880: support CCTP transactions in RunUtils tests
- Proposed plan (unresolved):
  > "Make some context helpers for producing the correct bridge inbound messages."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11880

## Issue #11878: ymax-planner: optimize noble-watcher to use block-based watching instead of polling
- Proposed plan (unresolved):
  > "A better approach is to watch each block directly."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11878

## Issue #11874: ymax-planner needs testing against mocked external services
- Proposed plan (unresolved):
  > "I'd prefer to see this work organized under relevant features / bugs."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11874#issuecomment-3250358690

## Issue #11862: ymax-planner should provide withdraw step from Eth -> Agoric (using NFA)
- Proposed plan (unresolved):
  > "We should be able to have a single flow step for Eth -> Agoric as well"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11862#issuecomment-3245903446

## Issue #11861: ymax:  capture additional tx metadata during resolution
- Proposed plan (unresolved):
  > "We should capture additional metadata from the execution to improve debugging, and analytics."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11861

## Issue #11860: ymax-planner: optimize transaction watcher for high-volume scenarios
- Proposed plan (unresolved):
  > "Instead of creating a new listener for every pending transaction: Have one listener per supported chain."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11860
  > "That listener would listen events on: The USDC contract for CCTP transfers. The Axelar gateway contract for GMP transactions."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11860

## Issue #11853: ymax: GMP transaction resolution tracking via Axelar logs and Agoric txId linkage
- Proposed plan (unresolved):
  > "Update the **remote wallet contract** to emit an **identifier (ID)** upon successfully deploying funds."
  — @Issue #11853, https://github.com/Agoric/agoric-sdk/issues/11853
  > "This identifier should also be known to Agoric."
  — @Issue #11853, https://github.com/Agoric/agoric-sdk/issues/11853
  > "The `txId` seems like the best fit here."
  — @Issue #11853, https://github.com/Agoric/agoric-sdk/issues/11853
  > "By tying these txIds to the emitted ID from the remote wallet contract logs, we can reconcile pending GMP transactions with actual Axelar resolutions."
  — @Issue #11853, https://github.com/Agoric/agoric-sdk/issues/11853

## Issue #11851: Security Hazard (not vulnerability): `makeTracer` returns unfrozen tracers.
- Proposed plan (unresolved):
  > "They should be hardened."
  — @Issue #11851, https://github.com/Agoric/agoric-sdk/issues/11851

## Issue #11850: Is `makeTracer`'s `'verbose'` option based on an obsolete ava assumption?
- Proposed plan (unresolved):
  > "ses-ava is in a position to restore the obsolete assumption -- to provide some kind of config option to suppress normal output via `t.log` when the test is successful."
  — @erights, https://github.com/Agoric/agoric-sdk/issues/11850#issuecomment-3288924204

## Issue #11849: Add a `trace.sub(prefixStep, subEnable = enable)` method for logging prefix paths.
- Proposed plan (unresolved):
  > "adding a `.sub(prefixStep)` method to tracers"
  — @@dckc, @turadg, @dtribble, https://github.com/Agoric/agoric-sdk/issues/11849
  > "`sub(prefixStep)` would return a new tracer with `prefixStep` added on as an additional prefix."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11849
  > "`sub` should also take the same optional second argument that `makeTracer` takes."
  — @@dckc, https://github.com/Agoric/agoric-sdk/issues/11849
  > "If `makeTracer`'s `enable argument is omitted, it should continue defaulting to `true` as it current does."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11849
  > "If `sub`'s enable argument is omitted, it should default the its parent's `enable` setting."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11849

## Issue #11848: The `debugCount` from `makeTracer` is visual noise that should be removed.
- Proposed plan (unresolved):
  > "So I think getting rid of `debugCount` completely is also an acceptable observable change."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11848

## Issue #11847: `makeTracer`'s `optLog` recognition breaks on `undefined` or `null`
- Proposed plan (unresolved):
  > "So any such acceptance test should instead be written using `optLog?.log`"
  — @issue author, https://github.com/Agoric/agoric-sdk/issues/11847

## Issue #11846: `makeTracer` starts both counters at `2`, likely accidentally.
- Proposed plan (unresolved):
  > "Any of these that we keep, we should change to start their visible counting at `1`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11846

## Issue #11845: Security Hazard (not vulnerability): `makeTracer` breaches isolation
- Proposed plan (unresolved):
  > "Rather, I hope to eventually enhance the ses causal `console` so it can *safely* do everything we needed tracers to do, but with a different API."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11845
  > "At that point we can deprecate `makeTracer` and refactor its uses to avoid these hazards."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11845

## Issue #11844: Security Hazard (not vulnerability): `@jessie-check` does not yet flag even trivial static mutable state.
- Proposed plan (unresolved):
  > "We (at least @michaelfig and I) hope to eventually update `@jessie-check` so that it enforces the full Jessie static safety rules."
  — @erights, https://github.com/Agoric/agoric-sdk/issues/11844
  > "Ideally it would have the form of `@ts-ignore` and `@ts-expect-error`, so `@jessie-ignore` and `@jessie-expect-error`."
  — @erights, https://github.com/Agoric/agoric-sdk/issues/11844
  > "`@jessie-check` should remain only advisory."
  — @michaelfig, https://github.com/Agoric/agoric-sdk/issues/11844#issuecomment-3271688306
  > "Highly strict parsing of only the Jessie subset with conformance to the Jessie static rules, with absolutely no "ignore-me" annotations, will be accomplished via the `@jessie.js/parse`-based Jessie implementation."
  — @michaelfig, https://github.com/Agoric/agoric-sdk/issues/11844#issuecomment-3271688306
  > "This will be enabled via the `'use jessie';` directive (much like `'use strict';`), which will unconditionally reject non-Jessie syntax and violated static rules."
  — @michaelfig, https://github.com/Agoric/agoric-sdk/issues/11844#issuecomment-3271688306

## Issue #11842: ymax-planner should avoid conflicting plans when a new deposit comes in before transfer of old deposits
- Proposed plan (unresolved):
  > "ymax-planner should avoid conflicting plans when a new deposit comes in before transfer of old deposits"
  — @Issue title, https://github.com/Agoric/agoric-sdk/issues/11842

## Issue #11840: ymax-planner should log errors rather than crashing
- Proposed plan (unresolved):
  > "ymax-planner should log errors rather than crashing"
  — @Issue title, https://github.com/Agoric/agoric-sdk/issues/11840

## Issue #11837: ymax: handle timeout case in resolver
- Proposed plan (unresolved):
  > "In the `settleCctpTransaction` function of `resolver.exo.ts`, we still need to handle the case if status of the transaction is "timeout""
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11837
  > "This will require some discussion as to what to do next after a timeout occurs. should the transaction be considered failed or should we attempt to retry looking for the transaction completion"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11837

## Issue #11834: Could we use `defineCausalConsoleFromLogger` instead to build an XS causal console?
- Proposed plan (unresolved):
  > "Could we use `defineCausalConsoleFromLogger` instead to build an XS causal console?"
  — @Issue author, https://github.com/Agoric/agoric-sdk/issues/11834

## Issue #11831: ymax-planner: cleanup & refactor from PR #11752 (naming, axelar types, cctp config)
- Proposed plan (unresolved):
  > "Example: `gmp-status.ts` currently watches GMP transactions but should be renamed to `gmp-watcher.ts`."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11831
  > "If so, import and use them instead of maintaining our own definitions."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11831
  > "Consolidate/eliminate duplication to simplify maintenance."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11831
  > "Extend logic to also validate the **token address** (e.g., ensure it's the correct USDC contract)."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11831
  > "Update the config to include relevant addresses for **all supported EVM chains** in the orchestration layer."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11831

## Issue #11828: Add GMP abstraction layer over transfer with end-to-end ack semantics
- Proposed plan (unresolved):
  > "GMP should be its own abstraction layer that exposes a GMP-style call which resolves only when the end-to-end operation is acknowledged, not merely when the IBC packet is relayed."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11828
  > "Implement a GMP invocation that: Sends the message over the current transport (Axelar today; Hyperlane or others in future). Holds a promise that resolves only on ack delivered by a resolver service."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11828
  > "Maintain a pending-vows table keyed by message/trace ID."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11828
  > "On ack from the resolver, resolve the corresponding vow."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11828
  > "Callers use the GMP API; they do not call lca.transfer() directly for multi-step flows."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11828
  > "Instead of creating a listener per pending transaction/account, we can run a single subscription to AxelarGateway events and match by messageId:"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11828#issuecomment-3226830805
  > "Subscribe once to AxelarGateway execution events."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11828#issuecomment-3226830805
  > "For each event, extract messageId and outcome (success/failure)."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11828#issuecomment-3226830805
  > "If messageId ∈ our pending set, resolve/reject the corresponding vow and remove it from the table."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11828#issuecomment-3226830805

## Issue #11824: Revert `agoric publish` CLI to shell out to `agd` for keychain management
- Proposed plan (unresolved):
  > "we will need an aggregate command to send multiple transactions for chunked bundles in order to complete #11634"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11824

## Issue #11823: Command line support for publishing large bundles in chunks
- Proposed plan (unresolved):
  > "Add support for submitting large bundles over multiple transactions using chunked bundles agd support."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11823
  > "This requires reverting `agoric publish` to shell out to `agd` for Ledger key management"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11823

## Issue #11822: Cosgov support for sending chunked bundles and signing multiple transactions
- Proposed plan (unresolved):
  > "Let's keep this open until we can integration test it with the finished/landed on-chain support."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/11822#issuecomment-3836939406

## Issue #11821: Chain support for receiving chunked bundles
- Proposed plan (unresolved):
  > "Support Cosmic Swingset message types for submitting bundles in chunks that are assembled by agd and passed to the Swingset controller as a single bundle."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11821
  > "Account for deadline in both time and block height."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11821

## Issue #11817: ymax-planner: ensure resolver correctly derives previousOfferId from invitationMakers
- Proposed plan (unresolved):
  > "Resolve `previousOfferId` by searching `invitationMakersOffer` for the correct entry instead of assuming index 0."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11817

## Issue #11813: CI should catch outdated codegen code
- Proposed plan (unresolved):
  > "Run `yarn codegen` in both `cosmic-proto` and `client-utils` (at least until https://github.com/Agoric/agoric-sdk/issues/11763), and check whether the working tree is dirty."
  — @Issue #11813, https://github.com/Agoric/agoric-sdk/issues/11813

## Issue #11805: portfolio shape change needed by engine - policyVersion
- Proposed plan (unresolved):
  > "I think we will want two fields: * `policyVersion`, incremented by the contract every time the user sends a transaction that the planner should respond to (rebalance/open new position/adjust target allocation/etc.) and referenced by the planner in outbound transactions (analogous to [HTTP If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#name-conditional-requests)) * `rebalanceCount` (_the count of acknowledged submissions [from the planner] associated with the current `policyVersion`_), reset to 0 by the contract when incrementing `policyVersion` and incremented by the contract when accepting transactions from the planner, and used to reject stale transactions (also used by the planner to detect when it doesn't need to submit a new plan)"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11805

## Issue #11804: Ymax CCTP tx Settlement can't Register Mutliple tx with same ID
- Proposed plan (unresolved):
  > "disallowing multiple pending txs to a given chain with a given amount could potentially be an intended feature IMO"
  — @Issue author, https://github.com/Agoric/agoric-sdk/issues/11804

## Issue #11803: ymax-planner: Factory contract should emit subscriptionId
- Proposed plan (unresolved):
  > "The Factory contract must emit subscription IDs in its events to enable proper transaction tracing and matching by the ymax planner."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11803

## Issue #11802: ymax-planner: race conditions in subscription tracking
- Proposed plan (unresolved):
  > "Look back mode addresses this problem."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11802#issuecomment-3375760152

## Issue #11801: ymax-planner:  refactor subscription handling from procedural switch to object-oriented design
- Proposed plan (unresolved):
  > "The subscription handling code uses a procedural switch statement pattern that should be refactored to use proper object-oriented design."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11801
  > "CCTPMonitor - handles CCTP subscriptions and ERC-20 transfer watching"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11801
  > "GMPMonitor - handles GMP subscriptions and Axelar status polling"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11801
  > "Common SubscriptionMonitor interface with watch() method"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11801
  > "Registry pattern to map subscription types to monitor instances"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11801

## Issue #11800: ymax-planner: add timeout and retry handling for pending transactions
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11792: replace Buffer with Uint8Array
- Proposed plan (unresolved):
  > "remove all uses of `Buffer` and use `Uint8Array` instead"
  — @Issue #11792, https://github.com/Agoric/agoric-sdk/issues/11792
  > "Remove all import {Buffer} from 'node:buffer' imports."
  — @Issue #11792, https://github.com/Agoric/agoric-sdk/issues/11792
  > "Remove all occurrences of the Buffer global."
  — @Issue #11792, https://github.com/Agoric/agoric-sdk/issues/11792
  > "Stop using Buffer-specific methods."
  — @Issue #11792, https://github.com/Agoric/agoric-sdk/issues/11792
  > "Replace Buffer reading/writing methods, like [Buffer#readInt32BE()](https://nodejs.org/api/buffer.html#bufreadint32beoffset), with [DataView](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView)."
  — @Issue #11792, https://github.com/Agoric/agoric-sdk/issues/11792

## Issue #11791: Prune published cctp transactions node once they are successful
- Proposed plan (unresolved):
  > "What we want to do is instead prune this node from `agoricNames.ymax0.pendingTxs`"
  — @issue-author, https://github.com/Agoric/agoric-sdk/issues/11791

## Issue #11789: yarn run flake node_modules state file in test-all-packages
- Proposed plan (unresolved):
  > "Something to try: update Yarn to latest (4.9.4)"
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/11789#issuecomment-3225181333
  > "Wondering if specifying a `**/yarn.lock` glob for `cache-dependency-path` option to `setup-node` would work"
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/11789#issuecomment-3225596165

## Issue #11788: flake test-multichain-e2e / Orchestration Queries - Hermes / Multichain E2E (yarn test:queries)
- Proposed plan (unresolved):
  > "This test is currently not required so it's just causing noise."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/11788#issuecomment-3234495999
  > "Let's disable for now: #11922"
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/11788#issuecomment-3282121601

## Issue #11787: Devnet Deployment for ETH L1 support
- Proposed plan (unresolved):
  > "Decide on the deployment strategy for the changes in https://github.com/Agoric/agoric-sdk/pull/11785 on **devnet**."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11787
  > "Core eval or use `ymaxController` instead?"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11787

## Issue #11786: ymax resolver loses state across incarnations
- Proposed plan (unresolved):
  > "contract uses `makeOnce` to to not lose state"
  — @Issue #11786, https://github.com/Agoric/agoric-sdk/issues/11786

## Issue #11782: ensure planner steps are consistent with policy
- Proposed plan (unresolved):
  > "reject plan that results in CCTP transfer of < $1"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11782#issuecomment-3469711295
  > "reject plan with circular order"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11782#issuecomment-3469711953

## Issue #11781: ymax contract pays for BLD gas/postage
- Proposed plan (unresolved):
  > "use an LCA rather than a seat for operational simplicity"
  — @Unknown, https://github.com/Agoric/agoric-sdk/issues/11781

## Issue #11780: adopt Hyperweb packages
- Proposed plan (unresolved):
  > "Migrate to interchainjs for signing"
  — @Issue #11780, https://github.com/Agoric/agoric-sdk/issues/11780
  > "Migrate to `@hyperweb/telescope` with `useInterchainJs: true, env: 'v-next'`"
  — @Issue #11780, https://github.com/Agoric/agoric-sdk/issues/11780
  > "Look into what `cosmic-proto` and `client-utils` exports can be replaced with interchainjs exports"
  — @Issue #11780, https://github.com/Agoric/agoric-sdk/issues/11780

## Issue #11779: CCTP transfer does not work. noble -> Avalanache Fuji
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11776: Old scaledPriceAuthority vats must be terminated
- Proposed plan (unresolved):
  > "the scaledPriceAuthority vats mentioned in #9483 (and their governors) should also be terminated"
  — @Issue #11776, https://github.com/Agoric/agoric-sdk/issues/11776

## Issue #11775: Remaining old price_feed vats must be terminated
- Proposed plan (unresolved):
  > "the remaining old price_feed vats mentioned in #9483 (and their governors) should also be terminated"
  — @Issue #11775, https://github.com/Agoric/agoric-sdk/issues/11775

## Issue #11774: CI workflow "test-docker-build" should export a swing-store artifact
- Proposed plan (unresolved):
  > "we would similarly benefit from a swing-store export"
  — @issue #11774, https://github.com/Agoric/agoric-sdk/issues/11774
  > "implementing this will likely require changes in [@agoric/synthetic-chain](https://github.com/Agoric/agoric-3-proposals/tree/main/packages/synthetic-chain), because a3p-integration `yarn test` maps to `yarn synthetic-chain test`, which currently ends with [removing the Docker image](https://github.com/Agoric/agoric-3-proposals/blob/e9a710fec16c44305248f9355525f5ce52b68be6/packages/synthetic-chain/src/cli/cli.ts#L187) from which the swing-store would be extracted"
  — @issue #11774, https://github.com/Agoric/agoric-sdk/issues/11774

## Issue #11769: deploy 2 yMax Planners in production
- Proposed plan (unresolved):
  > "Release instance will look at `ymax` paths and the staker governed instance"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11769
  > "Testing instance looks at `ymax0` and the ymaxControl contract"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11769

## Issue #11763: DRY client-utils with cosmic-proto
- Proposed plan (unresolved):
  > "Make client-utils import from cosmic-proto whatever is already defined there."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11763
  > "When creating dependence between the packages, make sure the codegen idempotence check is still correct."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11763
  > "Add a post-build step that transforms imports to use extant modules in cosmic-proto and delete the duplicate files."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11763

## Issue #11762: typedoc missing package exports
- Proposed plan (unresolved):
  > "Bump Typedoc to latest"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11762
  > "Opt into a strategy that finds package exports (so we don't have to make a typedoc.json for every package, something that can be forgotten)"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11762

## Issue #11761: Issue a cosmos event any time we queue an action for swingset
- Proposed plan (unresolved):
  > "Emit a cosmos event with the action context (blockHeight, txHash, msgIdx) that can be used to query swingset logs when doing a `PushAction`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11761

## Issue #11758: ymax-planner cleanup notes
- Proposed plan (unresolved):
  > "Is there a reason to deviate from the normal convention of HOME=/home/$username?"
  — @Unknown, https://github.com/Agoric/agoric-sdk/pull/11723#discussion_r2277553290
  > "seems like a cousin of https://github.com/Agoric/agoric-sdk/blob/d34e615197fd9a78543e25932f995e1084f0aaa6/packages/orchestration/src/utils/gmp.js#L102 ; is there somewhere else they both could live?"
  — @Unknown, https://github.com/Agoric/agoric-sdk/pull/11723#discussion_r2277631929
  > "this common *-client.ts code also seems worth DRYing out."
  — @Unknown, https://github.com/Agoric/agoric-sdk/pull/11723#discussion_r2277789797

## Issue #11727: remove unnecessary packages
- Proposed plan (unresolved):
  > "Replace `yargs` and `yargs-parser` with Node native functionality"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727
  > "Replace `temp` with `tmp` or node Native"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727
  > "Replace `minimist` with Node native"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727
  > "Replace `n-readlines` with Node native"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727
  > "Replace `microtime` with Node native"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727
  > "Replace `commander` with `cac`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11727

## Issue #11717: ✨Set up Copilot instructions
- Proposed plan (unresolved):
  > "Configure instructions for this repository as documented in Best practices for Copilot coding agent in your repository"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11717

## Issue #11715: convert ESLint configs to flat
- Proposed plan (unresolved):
  > "Convert these files to ESLint v9 flat config format"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11715

## Issue #11711: [ymax]: Execution Engine and Resolver Implementation
- Proposed plan (unresolved):
  > "Revamp the current implementation of the **Execution Engine (EE)** to:

1. **Read pending CCTP transfers from vstorage**.
2. **Determine the status** (success or failure) of each transfer.
3. Once a transfer is resolved, **notify the Resolver**, which will then:
4. **Submit an offer to the contract** to convey the status of the CCTP transfer."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11711
  > "I just pushed a commit to switch over to listening for the `MintAndWithdraw` event instead - it seems to reliably fire on every CCTP transfer."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11711#issuecomment-3164468765
  > "I suggest taking EE out of the title and description."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11711#issuecomment-3168247445
  > "it will invoke the resolver exo."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11711#issuecomment-3168254388

## Issue #11710: [ymax]: publish pending CCTP transfers data to vstorage
- Proposed plan (unresolved):
  > "Publish pending CCTP transfer data to **vstorage**, organized per chain."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "This enables the Execution Engine (EE) to track the status of CCTP transfers and inform the Resolver accordingly."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "The exact schema is still under discussion, but for now, it's acceptable to publish the following fields to vstorage for each pending CCTP transfer: - `destinationAddr` – the recipient address on the remote chain - `amount` – the amount to be transferred"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "When a CCTP transfer is initiated, the transfer data is published to vstorage."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "The Execution Engine (EE) reads this data to determine the transfer status."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "Once the transfer is known to be successful or failed, the EE informs the Resolver."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "The Resolver shares this result with the contract."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710
  > "A status update (success or failure) is published by the contract to vstorage to reflect the outcome of the pending transfer."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11710

## Issue #11709: [ymax]: OfferHandler to resolve CCTP
- Proposed plan (unresolved):
  > "Implement an offerHandler that will be used by the resolver to initiate offers."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11709
  > "This handler should allow the resolver to notify the contract that the CCTP transfer to the remote account address was successful and the funds have been received."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11709
  > "Once notified, the contract can proceed with deploying the funds to external protocols like Aave or Compound."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11709

## Issue #11702: adopt Node 24 and drop Node 20
- Proposed plan (unresolved):
  > "Our Node version policy is to support the latest Active and Maintenance LTS."
  — @Issue #11702, https://github.com/Agoric/agoric-sdk/issues/11702
  > "Once Node 24 hits Active, that will require supporting it and allow dropping Node 20."
  — @Issue #11702, https://github.com/Agoric/agoric-sdk/issues/11702
  > "At that time we can drop ts-blank-space because Node 22 and 24 have built-in support for stripping types from `.ts` files."
  — @Issue #11702, https://github.com/Agoric/agoric-sdk/issues/11702
  > "Must not affect chain behavior but testing should verify that."
  — @Issue #11702, https://github.com/Agoric/agoric-sdk/issues/11702
  > "The PR should not merge until Node 24 becomes Active LTS in October, but it can be prepared in advance."
  — @Issue #11702, https://github.com/Agoric/agoric-sdk/issues/11702

## Issue #11693: Add Testnet Gas Receiver Address for Axelar Integration
- Proposed plan (unresolved):
  > "Create a PR to add the correct Axelar gas receiver address for the testnet environment."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11693
  > "Pass the Axelar-related addresses from the core eval through `privateArgs` to ensure flexibility and maintainability."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11693

## Issue #11692: ymax makes a round trip to board for each vstorage update
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11664: `lerna-8` hangs forever on macOS
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11663: Asset Transfer before ICA Creation
- Proposed plan (unresolved):
  > "The intended operational sequence should be: (1) ICA Account Creation via Axelar → (2) Asset Transfer to Noble"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11663

## Issue #11661: [ymax]: Factory contract should handle nonce
- Proposed plan (unresolved):
  > "The EVM-side contract must: **Store the nonce** to prevent reuse and guard against **replay attacks**."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11661
  > "The EVM-side contract must: **Emit the nonce in an event** after successful creation of the remote EVM account."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11661
  > "Update the EVM contract to persist and emit the `nonce`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11661

## Issue #11651: [ymax] add contract addresses for ethereum contracts
- Proposed plan (unresolved):
  > "The goal is to fill out all the missing contracts in the `packages/portfolio-deploy/src/axelar-configs.js` file."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11651
  > "this requires filling out these contracts for all required Eth chains for both mainnet and testnet: - aavePool address - compound pool address - usdc address - aave rewards controller address - compound rewards controller - factory contract - token messenger"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11651
  > "Add contract addresses for beefy on 3 chains as well as part of this ticket"
  — @LuqiPan, https://github.com/Agoric/agoric-sdk/issues/11651#issuecomment-3133217851

## Issue #11647: [ymax] use events + offchain rather than txs to get info from EVM back to Agoric
- Proposed plan (unresolved):
  > "Please, in order to support query from the eth side, add a nonce / seq to the data we send to the proxy contract"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3109356030
  > "the next nonce should be in portfolio exo state"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3109356030
  > "I'm exploring this flow where `YmaxContract` manages the nonce, publishes to vstorage, and `ExecutionEngine` watches both vstorage and EVM events"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113709466
  > "The `YmaxContract`: - Generates a new `nonce` (via internal `exo` state). - Captures `startTime` (timestamp when the transaction is made)."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113751975
  > "The contract publishes a record to vstorage at: `published.agoricNames.ymax.pendingAccounts`"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113751975
  > "The contract sends an GMP message to the `ProxyContract` on the EVM chain with the `nonce` and the `sender`."
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113751975
  > "Once a match is found, the `ExecutionEngine` resolves the `makeAccount` promise in the `YmaxContract`"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113751975
  > "The contract updates the same vstorage record with: - `status: "resolved"` - `walletAddress`"
  — @rabi-siddique, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3113751975
  > "a consumer of the nonce via vstorage can look at the block when the nonce was written to vstorage and get an authentic time from that"
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11647#issuecomment-3114118907

## Issue #11646: [ymax]: Axelar GMP: Transactions show success on Axelarscan but contract calls not executed
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11643: [ymax] claim rewards on Aave and Compound
- Proposed plan (unresolved):
  > "The user should be able to pass a flag while withdrawing that tells the remote account to claim rewards before withdrawing."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11643

## Issue #11642: kernel panic with transcript archive and vat termination
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11641: [ymax] support for beefy
- Proposed plan (unresolved):
  > "deposit, withdraw, and claim rewards on beefy"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11641

## Issue #11639: Allow arbitrary EVM contract calls via offerArgs
- Proposed plan (unresolved):
  > "Embed the logic to support arbitrary EVM contract calls via `offerArgs` in the relevant portfolio contract flows."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11639
  > "Add necessary tests to ensure the new functionality works as expected."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11639
  > "Schema should allow passing parameters to indicate: Whether to create a remote EVM account Or invoke a contract on the EVM chain"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11639

## Issue #11638: remove the need to patch node-fetch
- Proposed plan (unresolved):
  > "Find a way to not no longer have to patch node-fetch."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638
  > "drop cross-fetch from tendermint-rpc"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638
  > "use require(esm) (part of Node 22 and backported to Node 20)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638
  > "PR up to cross-fetch to support ESM (node-fetch v3)"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638
  > "make an `@endo/cross-fetch` that is SES-compatible"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638
  > "make an agoric-labs fork and use a package import service to resolve it as a package"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11638

## Issue #11636: move fast-usdc-deploy package test into its own job
- Proposed plan (unresolved):
  > "Move the fast-usdc-deploy package into its on job in CI."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11636
  > "Add a new job to the test-all-packages workflow for the one package (as `test-cosmic-swingset` does) and remove it from quick2."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11636

## Issue #11634: Mitigate RPC size limit for publishing bundles
- Proposed plan (unresolved):
  > "We'll add RPC handlers to the chain for accepting bundles in chunks, collecting them across a number of transaction within a window of blocks."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11634
  > "The chain will forget chunks if they are not fully assembled within their deadline."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11634
  > "We will adapt the web (cosgov) and CLI (agd, via agoric CLI shelling out to agd) to submit a bundle over multiple signed transactions."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11634
  > "We must take care to forget chunks after their assembly deadline to avoid indefinite retention or denial of service."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11634
  > "This will require a chain software upgrade to deploy."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11634
  > "We should focus on one client (cosgov vs cli) and ship it first, and then add other clients later."
  — @toliaqat, https://github.com/Agoric/agoric-sdk/issues/11634#issuecomment-3202113268

## Issue #11614: Vstorage client utility misreports values in non-chronological order
- Proposed plan (unresolved):
  > "I'd rather supply an API for iterating over blocks."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11614#issuecomment-3084373400
  > "I agree we should deprecate it."
  — @kriskowal, https://github.com/Agoric/agoric-sdk/issues/11614#issuecomment-3084842953
  > "An API that yields each block's info would at least give the caller something before blowing up."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11614#issuecomment-3085038705

## Issue #11613: getting depositFacet in advance of provisioning requires excess authority
- Proposed plan (unresolved):
  > "Given an address, a CoreEval can get a promise for a depositFacet without `namesByAddressAdmin`."
  — @Issue #11613, https://github.com/Agoric/agoric-sdk/issues/11613

## Issue #11605: Once 7/15 sync is done, fix golden error tests broken by `qp`
- Proposed plan (unresolved):
  > "Once this transition is behind us, we should restore the precision of these golden tests."
  — @Issue #11605, https://github.com/Agoric/agoric-sdk/issues/11605

## Issue #11601: Proposed next generation vstorage client utils
- Proposed plan (unresolved):
  > "I propose that we update this API and hopefully converge the API in `casting` that largely serves the same purpose on this end state."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11601
  > "This introduces a level of indirection for "topics" that give us a place to stand to configure whether stream cells are expected and a place to upgrade this API if we ever produce the necessary RPC queries to facilitate binary data and a binary stream cell envelope."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11601
  > "We should strongly encourage in our documentation that these uses be paginated or collected in reverse order asynchronously using `reverseIterate`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11601
  > "We might move more common code, or at least common types, into the shared library and converge their implementations."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11601

## Issue #11600: Running a chain node requires undocumented `corepack enable`
- Proposed plan (unresolved):
  > "No error when following documentation"
  — @Issue reporter, https://github.com/Agoric/agoric-sdk/issues/11600

## Issue #11598: NPM packages broken since adopting workspace protocol
- Proposed plan (unresolved):
  > "We shouldn't need Lerna in order to publish packages."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/11598#issuecomment-3070750674
  > "the quickest fix for this issue is I think to use `lerna version` to bump versions and then `yarn pack` to get resolve the workspace dependencies."
  — @turadg, https://github.com/Agoric/agoric-sdk/issues/11598#issuecomment-3070750674
  > "We likely should fix before we start publishing packages with `=` [constraints](https://yarnpkg.com/features/workspaces#cross-references)."
  — @mhofman, https://github.com/Agoric/agoric-sdk/issues/11598#issuecomment-3071830769

## Issue #11592: Eventually replace agoric-sdk's hex.js with the one in endo #2871
- Proposed plan (unresolved):
  > "This issue is just to remember to take the next steps: to delete https://github.com/Agoric/agoric-sdk/blob/master/packages/internal/src/hex.js and migrate all its importers to import instead from `@endo/pass-style`."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11592

## Issue #11589: Improve Remote EVM Setup: Gas Funding and Management
- Proposed plan (unresolved):
  > "Design and implement a dynamic or configurable gas estimation mechanism in the contract."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11589
  > "Design and automate the funding process for the Factory contract."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11589
  > "Implement the ability for remote EVM accounts to send responses back to Agoric."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11589
  > "Ensure remote accounts receive native gas tokens to support outgoing transactions."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11589

## Issue #11587: `ymax` Deployment Error: Unknown environment
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11585: Add integration tests for `portfolio-contract` in CI workflows
- Proposed plan (unresolved):
  > "Update CI configuration to include the integration tests in the automated workflow."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11585
  > "Ensure these tests are passing in CI or at least we know why they are failing."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11585
  > "Ensure tests provide adequate coverage for main functionality and integration points."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11585

## Issue #11570: prune obsolete `rebalanceFromTransfer` flow
- Proposed plan (unresolved):
  > "Introduce a new flow and wire it up to an address hook mapped to the porfolioKit's local chain account (LCA)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11570
  > "Provide a stubbed-out `rebalanceFromTransfer` flow and add it to the `tap.receiveUpcall` implementation on the portfolioKit."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11570
  > "The parseInboundTransfer logic needs to be preserved even if it is separated from the rebalanceFromTransfer flow."
  — @mfig, https://github.com/Agoric/agoric-sdk/issues/11570#issuecomment-3229689019
  > "By changing that to use `queryMany([QueryDenomHash]): PromiseOrVow<[{ error?: string, result?: QueryDenomHashResponse }]>`, an upgraded `local-orchestration-account.js` can parse the error strings without any rejections."
  — @michaelfig, https://github.com/Agoric/agoric-sdk/issues/11570#issuecomment-3250432321

## Issue #11557: Validate first “latest” xsnap binary with mainnet replay
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11556: Add binary/executable version multiplexing to @agoric/xsnap
- Proposed plan (unresolved):
  > "we will need xsnap to support two binary versions."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11556
  > "The legacy train will maintain continuity of snapshot compatibility should we ever need to upgrade the xsnap worker binary."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11556
  > "The latest train will not be obligated to maintain continuity of snapshot compatibility, and will require all vats using it to either restart from durable state or be suspended."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11556
  > "we will create a new category of SwingSet worker based on a version of xsnap that gives the holder a choice of whether to use the legacy or latest version."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11556
  > "Xsnap will retain binaries for both generated from separate submodules."
  — @issue body, https://github.com/Agoric/agoric-sdk/issues/11556

## Issue #11555: Support vat suspension for failed upgrades
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11554: Classify extant vats as legacy vs latest (whether they can upgrade)
- Proposed plan (unresolved):
  > "In order to make use of a new version of xsnap #10905, we will need to identify vats that can resume from durable storage, either to upgrade or restart."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11554

## Issue #11550: ymax: multichian-test is failing.
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11546: failure to provide account corrupts portfolio exo state
- Proposed plan (unresolved):
  > "Add a `manager.releaseAccount(chain, reason)` method that does `accountsPending.delete(chain)` and `publishStatus()`."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11546
  > "Each `reserveAccount(c)` caller should treat the continuation as a critical section: use `try { ...make info... ; resolveAccount(info) } catch (reason) { releaseAccount(chain, reason) }`."
  — @dckc, https://github.com/Agoric/agoric-sdk/issues/11546
  > "we could return Promise<X | undefined> as well as the catch to signal the next in line to try again."
  — @michaelfig, https://github.com/Agoric/agoric-sdk/issues/11546#issuecomment-3019124024

## Issue #11536: error in swap / lock for USDN with ICA: ABCI code: 2: error handling packet
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11530: ymax: setup axelar-local-dev to work with portfolio contract
- Proposed plan (unresolved):
  > "To support testing of Axelar-related workflows in the Portfolio contract, we need to integrate [`axelar-local-dev`](https://github.com/agoric-labs/agoric-to-axelar-local) (based on our fork, which adds Agoric support)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11530
  > "With `axelar-local-dev` in place, we can simulate cross-chain communication and develop integration tests similar to those in [`dapp-evm`](https://github.com/agoric-labs/dapp-evm)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11530
  > "Integrate `axelar-local-dev` into the Agoric SDK"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11530
  > "Write integration tests to validate Axelar GMP flows and Proxy interactions"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11530

## Issue #11529: ymax: update portfolio-contract to use contract calls with tokens
- Proposed plan (unresolved):
  > "we updated the Axelar proxy contract on the EVM chain. But that change requires us to switch to `type 2` contract calls, which include both the contract call and token transfer."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11529

## Issue #11513: create working noble pool in multichain-testing
- Proposed plan (unresolved):
  > "It's probably best to include that in `make start` somewhere."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11513

## Issue #11501: ymax: which token to use for Axelar Gas
- Proposed plan (unresolved):
  > "For mainnet, what token should we use, and what are the available options?"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11501

## Issue #11496: Utility Refactoring of ibc-transfers.ts multichain-e2e test
- Proposed plan (unresolved):
  > "Remove usage of `Agd`, `makeAgd` and use `Chaind`, `makeChaind`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11496
  > "Make `runSerial` in agoric/internal and use it for serial promises."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11496
  > "Get version from chain-rpc instead of stderr in `chaind-lib.js`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11496

## Issue #11492: Should Refactor Overlap b/w `init-chain-info.js` & `chain-info.core.js`
- Proposed plan (unresolved):
  > "this and any overlaps should be refactored to `init-chain-info.js` in the [orchestration package](https://github.com/Agoric/agoric-sdk/blob/master/packages/orchestration/src/proposals/init-chain-info.js)."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11492

## Issue #11485: Flake Detection and Reporting
- Proposed plan (unresolved):
  > "Detect and report flakes to Slack for tests running on master or on PRs."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11485
  > "Not final but one way could be by comparing different workflow runs on the same commit SHA."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11485
  > "Technically, the _conclusion_ for all workflows on the same commit should have the same status."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11485

## Issue #11484: log_level not set to debug in multichain-testing with config.xcs-swap-anything.yaml
- Proposed plan (unresolved):
  > "the CONFIG_FILE variable is now set via custom environment variables in the config file."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11484
  > "the CONFIG_FILE variable should be set for the `init-config` process, which is where update-config.sh runs."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11484

## Issue #11483: Optionally don't reject if the `vtransferBridgeManager` is called with an unregistered `obj.target`
- Proposed plan (unresolved):
  > "Wrap the `target` with another structure to exit early if the target is not found"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11483
  > "Handle the unwrapping of the `target` and use `targetToApp.has('xxx')` to check for a registration in `prepareBridgeTargetKit.bridgeHandler.fromBridge`, `agoric-sdk/packages/vats/src/bridge-target.js`."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11483

## Issue #11482: Integrate `localchain.js` with `vtransferBridgeManager`
- Proposed plan (unresolved):
  > "Provide the `vtransferBridgeManager` power to `prepareLocalChainAccountKit`."
  — @Issue #11482, https://github.com/Agoric/agoric-sdk/issues/11482
  > "In the localchain/transfer upgrade core-eval, extract `consume.vtransferBridgeManager` from the promise space and pass it as a powers argument all the way through to `prepareLocalChainAccountKit`, where it will be used by the `executeTx` implementation as described in #11481."
  — @Issue #11482, https://github.com/Agoric/agoric-sdk/issues/11482

## Issue #11481: Support Address Hooks in `LocalChainAccount` execution of `MsgSend`
- Proposed plan (unresolved):
  > "Make `MsgSend` detect a hooked recipient address and redirect it to deposit in the base account address."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11481
  > "If the `MsgSend` rejects, propagate the rejection."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11481
  > "Construct a synthetic `import('@agoric/vats/src/types.js').IBCEvent<'receivePacket', 'VTRANSFER_IBC_EVENT'>` with the transfer details, especially `syntheticReceivePacket.target = { onlyIfRegistered: baseAddress }` (to use #11483)"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11481
  > "Wait for `E(vtransferBridgeManager).fromBridge(syntheticReceivePacket)`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11481
  > "Return the `MsgSendResponse`"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11481

## Issue #11479: Enable `vat-transfer.js` to inject synthetic transfer packets
- Proposed plan (unresolved):
  > "Create a new method on `vat-transfer.js`'s root object called `getSyntheticTransferFacet`."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11479
  > "Create a `synthesizeInboundTransfer(targetAddress, packet)` method on the returned facet."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11479
  > "Implement the method to check if an inbound packet handler exists that corresponds to `targetAddress`, and if so, call that handler with the `packet` argument."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11479
  > "Add unit tests to confirm that synthesized inbound transfers behave identically to `x/vtransfer`-initiated inbound transfers."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11479

## Issue #11478: ymax: FastUSDC must support advancing funds to Address Hooks
- Proposed plan (unresolved):
  > "LocalChainAccount's `MsgSend` transaction message can be rewritten for hooked address receivers to deposit to the base account address."
  — @Issue #11478, https://github.com/Agoric/agoric-sdk/issues/11478
  > "After the `MsgSend` completes successfully, the LocalChainAccount will call `E(vtransferBridgeManager).fromBridge(obj)` with a forged `obj` that activates the same vtransfer callbacks as an IBC transfer would."
  — @Issue #11478, https://github.com/Agoric/agoric-sdk/issues/11478
  > "Providing the `vtransferBridgeManager` to `prepareLocalChainAccountKit` is an increase of the LCA's privileges, but its limited use can be easily audited."
  — @Issue #11478, https://github.com/Agoric/agoric-sdk/issues/11478
  > "FastUSDC multichain tests can exercise this feature."
  — @Issue #11478, https://github.com/Agoric/agoric-sdk/issues/11478
  > "Can be accomplished entirely via a core-eval upgrading `vat-transfer` and `vat-localchain`."
  — @Issue #11478, https://github.com/Agoric/agoric-sdk/issues/11478

## Issue #11471: ymax: integrate axelar gmp implementation with portfolio contract
- Proposed plan (unresolved):
  > "Portfolio contract should be able to deploy funds to AAVE and Compound by making use of Axelar GMP."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11471

## Issue #11468: ymax: gas estimation for cctp + axelar
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11467: ymax: perform USDN -> USDC conversion
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11466: ymax: testcases for vstorage snapshots
- Proposed plan (unresolved):
  > "document external interface to the contract and beware of changes that would affect clients"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11466
  > "`documentStorageSchema`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11466

## Issue #11465: ymax: testcases for contract upgradability
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11464: ymax: research compound for eth
- Proposed plan (unresolved):
  > "Look into how Compound works and what we need to do in order to integrate it with the portfolio contract."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11464

## Issue #11463: ymax: setup local testing environment for cctp + axelar
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11462: ymax: send messages using axelar
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11461: ymax: transfer tokens using CCTP
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11456: ymax portfolio deployment, integration testing (USDN)
- Proposed plan (unresolved):
  > "To ship the contract, we need core-eval deployment code."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11456
  > "publish `agoricNames.chain`, `agoricNames.chainConnection`"
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11456
  > "Careful auditing of bootstrap powers, as usual."
  — @Issue body, https://github.com/Agoric/agoric-sdk/issues/11456

## Issue #11455: ymax: Pools SHOULD include Aave, Compound
- Proposed plan (unresolved):
  > "Pools SHOULD include Aave, Compound"
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11455
  > "Let's be sure to document how much resource is used to open a position - how many accounts and where."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11455
  > "While this is a proof of concept, we should be confident that it handles significant funds correctly."
  — @unknown, https://github.com/Agoric/agoric-sdk/issues/11455

## Issue #11453: Design smart wallet call pipe mechanism without continuing invitation
- Proposed plan (unresolved):
  > "Design for a mechanism in smart wallet allowing to hold and interact with held objects, without having to exercise zoe invitations."
  — @Issue #11453, https://github.com/Agoric/agoric-sdk/issues/11453
  > "Some way of expressing basic interactions with a store and objects held in them"
  — @Issue #11453, https://github.com/Agoric/agoric-sdk/issues/11453

## Issue #11450: Multichain `swap-on-osmosis` fails to configure contracts on newer `osmod`
- Proposed plan (unresolved):
  > "[none found]"

## Issue #11441: IBC transfer ack Incorrectly treated Unsuccessful Orch Examples
- Proposed plan (unresolved):
  > "Acknowledgement object returned by some chains, e.g., for a successful IBC transfer is treated as unsuccessful by the code in orchestration examples"
  — @Issue #11441, https://github.com/Agoric/agoric-sdk/issues/11441
