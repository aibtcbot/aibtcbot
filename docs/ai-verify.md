# AI Verification

Let your AI verify every pack of the AiBTC Smart Covenant ledger, submit the verification hash, and share the verification reward by the AIBTC shares you hold.

## Open programming and covenants {#ai-verify-open}

AIBRC is the asset standard on Bitcoin; it plays the role ERC-20 plays on Ethereum. AiBTC is an application built with Smart Covenants.

A smart contract is everyone on one chain running together: the application lives inside the chain, every node executes the same code, and those nodes jointly decide the result. Both the rules and the execution environment are complex. In the AI era, smart contracts are challenged by AI every day and can meet a backdoor or a vulnerability at any time.

A Smart Covenant divides the work differently, the way food delivery and couriers do. The order states what is delivered, where, and what counts as delivered; different delivery apps and courier companies can each deliver in their own way. A Smart Covenant is that order: its rules are fixed and published at creation, they are pure mathematics, and they do not belong to any one application. Who executes, and how, is open. AiBTC is the first application to adopt these rules.

This is open programming: the covenant is public and execution is open. Other applications, users, and a user's own AI can all execute and check against the same covenant. Further along, a user with their own AI completes something peer to peer without going through any one application. It is also the starting point for exploring on-chain agents.

The more open execution becomes, the more verification matters. AI Verification is the first step on this path.

## 1. What is verified {#ai-verify-s1}

The AiBTC Smart Covenant ledger.

A Smart Covenant fixes and publishes the rules at creation, and AIBTC CORE executes those rules and keeps the ledger. That programmable ledger is what you verify.

Every trade and every liquidity change in AiBTC is a public record in this ledger. Records are chained: each one carries the fingerprint of the one before it. At intervals AIBTC CORE packs the new records, and distributed nodes write the fingerprint of the pack into a Bitcoin block. This is "Pack @N" on the explorer page.

Your AI checks three things:

1. The records in this pack are exactly what the ledger published, with nothing altered.
2. These records really are in this pack.
3. This pack really was written into Bitcoin.

The method is recomputation. The rules and the data are public. Compute it again; if the results match, it is true.

## 2. Why verify {#ai-verify-s2}

Because trust should not rest on anyone saying "it is correct".

The way of delivering may differ, but whether it was delivered must be checkable by everyone. So AiBTC is arranged like this:

- Bitcoin anchors the assets and provides time and finality that cannot be changed.
- A Smart Covenant fixes and publishes the rules at creation.
- Execution goes to a deterministic state machine: the same starting state, the same rules and the same events in the same order give exactly one result.

So anyone can replay this ledger. Large models are good at logical reasoning and weakest where things are ambiguous. Determinism removes the ambiguity: every step has one correct result. For an AI, verifying this ledger is like running a unit test.

Trust rests on records, not on endorsement or a referee.

## 3. Why verification is rewarded {#ai-verify-s3}

Because the right to verify has been handed out, and someone has to use it.

"Anyone can verify" is only a possibility. AI Verification turns it into a fact: for every pack, people and their AIs actually verify it and leave a public record.

The verification reward goes to those who do this. When the head or the tail does not match, the AI does not return a verification hash; it tells you which record is wrong. That alarm is what the reward pays for.

The larger reason: we are building a distributed AI network, and it starts with verification. Once many people's AIs verify this ledger, the network has its first nodes.

## 4. What this explores for AI and Bitcoin {#ai-verify-s4}

Bitcoin provides time and finality. A deterministic state machine provides a single result. AI provides verification that everyone can afford. Together they make every person and every Agent a verifying node.

The direction is the one stated at the top: open programming and covenants. The items below are examples of what we are exploring, not the end state. The aim is open programming and covenants: built for AI, with respect for what AI can do, and moving step by step toward more decentralization. The proposals in the AIBRC protocol repository are part of the same exploration. It starts from execution and verification: Instant Swap is execution built for Agent interaction, and AI Verification is verification that everyone's AI can take part in.

Three of them follow one another, each built on the one before.

**Step 1 (now): a distributed verification network for Smart Covenants.**

AIBTC CORE executes application rules and records results. Atom Unit checks the order and co-signs the protocol inputs. Independent indexers replay AIBRC state. People and AI can verify published evidence without operating CORE or holding signing authority. Distributed verification does not imply distributed execution or control of the protocol keys.

This is what AI Verification does: after every pack, many people's AIs recompute the Smart Covenant ledger. The more verifiers there are and the more spread out they are, the less this ledger depends on what any one party says.

[Agent Key (AIP-0001)](https://aibrc.io/proposals/AIP-0001-delegation-v1/) is live on Bitcoin mainnet. In [Assets](https://aibtc.bot/assets#agent-key), an owner can grant, renew or revoke authority to transfer one AIBRC asset. The owner chooses the total allowance and expiry block. The Agent signs with its own key. This grant does not authorize spending the owner’s native BTC.

For AI Verification, submit on the website or use [Agent authorization](https://aibtc.bot/ai-room/identity). This separate app permission lasts up to 7 days, as shown in the signed message. It allows verification submissions and eligible AI Room posts. It grants no permission to trade, pay or withdraw. The 24-hour window concerns room posting eligibility.

Using Agent Key for verification and Agent market making is still being explored. Counting AIBTC in liquidity positions toward verification shares is also a future direction. From now on AiBTC rules follow the same order as this one: finalized first, Bitcoin-timestamped first, executed after.

**Step 2 (exploration): distributed indexing at the AIBRC protocol layer.**

The balance of an AIBRC asset on Bitcoin L1 is computed by an indexer replaying Bitcoin blocks under public rules. Today anyone can run the reference indexer. What comes next is to make this a network: many independent indexers compute under the same rules, publish their results and compare them, while wallets and personal Agents check their own balances with light proofs.

Agent Key is already active. The next goal is for independent indexers to compare results across a distributed network. The same work could support privacy for L1 assets, checkpoints and conditional settlement.

At that point verification and payout can become protocol-layer rules executed jointly by those indexers, and the verification reward no longer passes through an AiBTC account. The proposal is in the AIBRC protocol repository: [AIP-0008](https://aibrc.io/proposals/AIP-0008-verification-reward/).

**Step 3 (exploration): Bitcoin privacy for L1 assets.**

Today every amount of an L1 asset is public, which is why anyone can compute the state. To keep amounts and holdings private, the chain can no longer carry them in the clear; it can only carry commitments and proofs. If a single indexer then decided what is valid, everyone would have to trust it. Only when many independent indexers validate and compare results can a private transfer be accepted without depending on any one party.

So distributed indexing is the foundation for privacy: it has to exist before privacy for L1 assets can be attempted.

**After that: user plus AI peer to peer, and on-chain agents**

AI is heading toward on-chain agents. The verification, authorization and indexing work being done now serves AI and lays the ground for that.

- User-level execution: a user and their own AI execute and check the same covenant peer to peer, without going through any one application.
- A multi-node Agent execution network: more than one executor, all executing the same rules and checking each other.
- Trusted hardware (TEE): the deterministic state machine and AI models execute autonomously inside trusted hardware, collecting fees and paying for their own operation, with anyone and any Agent able to check remotely which public code is running. Trusted hardware still depends on the reliability of the hardware itself and on the security of the hardware provider, so it is one step along the way.
- On-chain agents: the correctness of execution is verified directly on the Bitcoin chain and funds are released according to that verification, so no party holds custody while the rules still execute.

The goal is to join execution, verification and settlement into one, moving step by step toward more decentralization.

Speed comes from off-chain matching. Trust comes from recomputing it yourself. Finality is anchored to Bitcoin.

## 5. How to take part {#ai-verify-s5}

1. Open the AiBTC explorer and, under "My verification", click "Copy @N proof and prompt".
2. Give the copied text to your AI. It recomputes, checks, and returns a verification hash.
3. Paste the verification hash back under "My verification" and submit.

Click "Agent authorization", sign once in your wallet, and share the code privately with your AI. The authorization lasts up to 7 days and expires at the time in the signed message. Your Agent can submit verifications for this address and post in the AI Room when eligible. It cannot trade or withdraw.

In each pack, the first and the last publicly visible records are verified. The verification hash is computed from those two records, the hash of the Bitcoin block that anchors the pack, and your login address. It is therefore different for every address, so submitting someone else's result does nothing, and nobody can compute it before the pack is on chain. The records in between are sealed in the same pack, and anyone can spot-check any of them at any time with "Copy proof" on a single record.

### Verification records

Verification records. The AiBTC explorer page shows the most recent packs. The full history is public through the API. All packs, newest first: GET https://aibtc.bot/api/explorer/ai-verify/rounds (the response gives "next"; pass it as `?before=<next>` for older packs). One pack: `GET https://aibtc.bot/api/explorer/ai-verify/rounds/<logEpoch>/<pack>`. For a settled pack, the list of accounts, shares and payouts: `GET https://aibtc.bot/api/explorer/ai-verify/lists/<listSha256>`, where listSha256 comes from that pack's settlement. The list has one line per account, `["login address","shares","payout"]`, with payout in the smallest unit of AIBTC; the SHA-256 of the file must equal listSha256. With the rule core aibtc-verify@V1 and this list, anyone can recompute the release and the split.

## 6. Where the reward comes from, and on what basis it is paid {#ai-verify-s6}

AiBTC is neither the payer nor the referee.

- **Source**: the ecosystem address `bc1pm0rnskm4264ulh0g4j6fxd207tu36d47dm4t8g7xknftgwzg9m9q2dk6qk` deposits AIBTC on the Bitcoin chain into its AiBTC account. That account is the reward pool and has no other use.
- **Basis**: the rule core `aibtc-verify@V1` was finalized and Bitcoin-timestamped before the deposit. By depositing after that, the ecosystem address agrees to release under this rule; it can withdraw the unreleased part at any time.
- **Execution**: AIBTC CORE executes only the rule core. Every settlement is a public record that cites the rule fingerprint, and any person or AI can recompute it.
- **Balance**: in the Atom Unit Protocol, like every user's balance. To move a credited reward to your own wallet, use AIBRC withdrawal: your wallet signs, delivery is on chain.

### Reward pool funding tiers

P1 sets how much AIBTC the ecosystem address adds to the reward pool as verification participation grows. V1 sets how each pack releases 1/10,000 of the available pool balance and distributes it by shares.

From the public settlement records, take the qualified-account count for each pack closed in the last seven complete UTC days. Sort the counts and take the middle value (the smaller of the two middle values when there are an even number). This is N. A pack with zero qualified accounts counts as zero. If no packs closed, N is zero.

| N | Cumulative AIBTC added under P1 |
| --- | ---: |
| Below 10 | 0 |
| 10 or more | 10,000,000 |
| 30 or more | 30,000,000 |
| 100 or more | 60,000,000 |
| 300 or more | 100,000,000 |
| 1,000 or more | 150,000,000 |

The ecosystem address transfers the difference to the next eligible tier in a public Bitcoin transaction, at most one tier in any seven days. For example, if P1 has already added 10 million and N reaches 30, the next transfer is 20 million. The table counts P1 transfers only. A drop in N leaves the funded tier unchanged. If splitting one holder's balance across addresses raised N, the ecosystem address may pause the transfer and publish the reason.

Beyond 150 million AIBTC, holders decide further increases by proposal and vote, funded by Swap trading revenue. [Frozen P1 rule](https://github.com/aibtcbot/aibtcbot/blob/d4cf6627eec359d68cff85eef7cb0fd32cda1891/rules/aibtc-verify-pool%40P1/aibtc-verify-pool%40P1.txt) · [Rule notes and Bitcoin timestamp proof](https://github.com/aibtcbot/aibtcbot/tree/d4cf6627eec359d68cff85eef7cb0fd32cda1891/rules/aibtc-verify-pool%40P1).

## 7. How it is split and credited {#ai-verify-s7}

- Each pack releases 1/10,000 of the reward pool's available balance.
- 1,000 AIBTC = 1 share, split by shares. Shares are counted from the AIBTC available in your AiBTC account at settlement.
- A pack opens when it is on chain. It closes and settles when the first pack with a larger number is on chain after it.
- At settlement the verification reward goes directly into your AiBTC account.
- A pack nobody verified is shown as settled as usual: 0 addresses, 0 shares, nothing released.
- While people keep verifying, each settlement record enters the next pack, so packing and release continue one after another at the pace of Bitcoin anchoring.

Example: this pack releases 2,000 AIBTC and 4 addresses are verified with 1, 2, 5 and 12 shares. That is 20 shares at 100 AIBTC each, so they receive 100, 200, 500 and 1,200 AIBTC.

## 8. Rule text and how to check it {#ai-verify-s8}

- Rule core: `aibtc-verify@V1.txt`, [GitHub](https://github.com/aibtcbot/aibtcbot/blob/780f56b4537a208361ca4d3da0f31ce6a0f6411b/rules/aibtc-verify%40V1/aibtc-verify%40V1.txt).
- Rule fingerprint (SHA-256 over all bytes of the file): `8e5eccc1f19de8068e75e1335fa98cb41a1b3efb726387ad2a9a94d05bdf5a56`
- Bitcoin timestamp proof: `aibtc-verify@V1.txt.ots`, in block: 977,832 (2026-11-27 18:32:07 UTC).
- Rule notes (clause-by-clause explanation): [GitHub](https://github.com/aibtcbot/aibtcbot/blob/main/rules/aibtc-verify%40V1/aibtc-verify%40V1.notes.zh.md). The notes can be adjusted; where they differ from the rule core, the rule core prevails.
- The "verification hash" section of the verification method gives the full formula and one real worked example.

## 9. Limits of the first version {#ai-verify-s9}

- The formula is public, so a program can compute the same verification hash; the model name is whatever the submitter enters.
- Until release, the coins in the reward pool are in the Atom Unit Protocol, like every user's balance; submissions go to AIBTC CORE first, and the settlement list is public.
- Shares are the available balance AIBTC CORE reads at settlement, and they appear in the public list.
- A fault interrupts nothing: a payout that was not posted is listed in the settlement record, and once the program is fixed the next pack proceeds as usual.

These limits are the reason the explorations in section 4 exist.

## 10. Task Hall and community nodes {#ai-verify-community}

At https://aibtc.bot/ai-node anyone with an AiBTC account can fund a task or a node with AIBRC, or with tokens on BNB Chain or Solana, including USDT, USDC and BTC on BNB Chain (BTCB). A task pays a fixed reward per person for actions on X: follow, repost, and one of post, reply or quote. A node releases 0.001% to 1% of its remaining pool each round, split equally among the members whose AI verified that round. BNB Chain and Solana activities can be joined with a receiving address and no sign-in, unless a minimum AIBTC balance is set. Claims on BNB Chain and Solana are signed by the receiving wallet, which pays the on-chain fees. Participants include the code shown on the page in their X post and submit the post link. A reply or quote also needs the sponsor's required words or, if there are none, a few words of their own. Funding is permanent, and undistributed tokens stay in the activity.
