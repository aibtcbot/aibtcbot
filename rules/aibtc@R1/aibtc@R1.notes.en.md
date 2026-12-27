# aibtc@R1 rule notes: why it is written this way

The R1 rule text is on chain: `inscriptionText()` on contract `0xed976e7b95d099c60318ef848c73d584ee5eb08a` returns the full text, and `INSCRIPTION_TEXT_SHA256` returns its SHA-256. The contract has no write interface for changing rules or parameters.

The text itself holds only parameters and mathematics. This page explains why, so that people and AI can read the text with its purpose in mind. This page can be adjusted; where it differs from the rule text, the rule text prevails.

## 1. Open programming and covenants

AIBRC is the asset standard on Bitcoin; it plays the role ERC-20 plays on Ethereum. AiBTC is an application built with Smart Covenants.

A smart contract is everyone on one chain running together: the application lives inside the chain, every node executes the same code, and those nodes jointly decide the result. In the AI era, smart contracts are challenged by AI every day and can meet a backdoor or a vulnerability at any time.

A Smart Covenant is like a delivery order: it states what is delivered, where, and what counts as delivered, and different applications can each deliver in their own way. Its rules are fixed and published at creation, they are pure mathematics, and they do not belong to any one application. Who executes, and how, is open. This is open programming: other applications, users, and a user's own AI can all execute and check against the same covenant.

## 2. Why EVM becomes the rule base for Bitcoin

Bitcoin has deep, widely recognized value and a public ledger; EVM has a mature smart-contract language and developer ecosystem. AiBTC connects the two, so smart-contract rules serve Bitcoin L1 assets.

Not moving BTC to another chain first, but bringing EVM's capabilities back to Bitcoin.

Bitcoin answers "where do assets and rules come from", EVM defines "how to calculate", AIBTC CORE handles "how to execute", and verifiers check "does the result follow the rules".

How is this different from other Bitcoin programmability routes? Some routes put a virtual machine inside Bitcoin transactions, so every action runs on-chain; others first bridge BTC to another chain and use that chain's contracts. R1 takes a third path: the asset and its rule identity are recorded on Bitcoin, the rules are pure math in an immutable public contract, and instant trades apply that same math in the unified account — no on-chain transaction per trade, yet every step is written to a replayable event hash chain.

## 3. What AI does here

Explicit parameters, triggers, formulas and result records give Agents a basis to understand and check trades. People state the goal, tools understand the rules, and execution leaves evidence.

Public rules answer "how it should be calculated"; execution records answer "what actually happened". Verification puts the two together and checks that they match. Large models are good at logical reasoning and weakest where things are ambiguous. Determinism removes the ambiguity, so for an AI, checking one R1 trade is like running a unit test.

## 4. What this explores for AI and Bitcoin

The direction is open programming and covenants: the covenant is public, execution is open, and a user with their own AI can complete something peer to peer. It is also the starting point for exploring on-chain agents. AI is heading toward on-chain agents; the verification, authorization and indexing work being done now serves AI and lays the ground for that. The items below are examples of what we are exploring, not the end state. The aim is open programming and covenants: built for AI, with respect for what AI can do, and moving step by step toward more decentralization. The proposals in the AIBRC protocol repository are part of the same exploration. It starts from execution and verification: Instant Swap is execution built for Agent interaction, and AI Verification is verification that everyone's AI can take part in. Three of them follow one another, each built on the one before.

- **Step 1 (now): a distributed verification network for Smart Covenants.** After every pack, many people's AIs recompute the AiBTC Smart Covenant ledger. This is AI Verification. The more verifiers there are and the more spread out they are, the less this ledger depends on what any one party says. Agent Key (AIP-0001) is live for scoped AIBRC payments. AI Verification uses a separate app authorization for up to 7 days. It also permits eligible AI Room posts and grants no spending rights. Applying Agent Key to verification and market making remains a research goal.
- **Step 2 (exploration): distributed indexing at the AIBRC protocol layer.** The balance of an AIBRC asset on Bitcoin L1 is computed by an indexer replaying Bitcoin blocks under public rules. The exploration is to make this a network: many independent indexers compute under the same rules, publish their results and compare them. L1 assets are decentralized only when indexing is distributed. Agent Key is active on mainnet. Distributed indexing could help more participants independently verify grants and payments, and support privacy for L1 assets, checkpoints and conditional settlement.
- **Step 3 (exploration): Bitcoin privacy for L1 assets.** To keep amounts and holdings private, the chain can no longer carry them in the clear; it can only carry commitments and proofs. If a single indexer then decided what is valid, everyone would have to trust it; only when many independent indexers validate and compare results can a private transfer be accepted without depending on any one party. So distributed indexing is the foundation for privacy.

After that:

- User-level execution: a user and their own AI execute and check the same covenant peer to peer, without going through any one application.
- A multi-node Agent execution network: more than one executor, all executing the same rules and checking each other.
- Trusted hardware (TEE): the deterministic state machine and AI models execute autonomously inside trusted hardware, collecting fees and paying for their own operation, with anyone and any Agent able to check remotely which public code is running. Trusted hardware still depends on the reliability of the hardware itself and on the security of the hardware provider, so it is one step along the way.
- On-chain agents: the correctness of execution is verified directly on the Bitcoin chain and funds are released according to that verification, so no party holds custody while the rules still execute.

The goal is to join execution, verification and settlement into one, moving step by step toward more decentralization.

Starting from R1, the covenant system can keep exploring more applications through new rule versions, reference addresses and parameter designs, together with matching execution and verification.

## 5. Why R1 is written this way

- **Only parameters and pure math (articles 02 to 06).** Given the trade amount, market stage and rule parameters, there is an explicit method for how fees are computed and how rule fees are split. So every step has one correct result, and any person or AI can recompute it.
- **The rule identity is written into Bitcoin (article 01).** The parameter line `aibtc@R1:<reference contract address>:T<tax>:C<destination>` is written to the genesis root transaction, in the same transaction as the AIBRC deployment. So which rule an asset uses can be read from Bitcoin, and it cannot change after creation.
- **The contract is immutable and has no write interface (articles 09 and 11).** Future extensions require a new version, a new address and new assets with explicit new parameters; existing assets keep their versions and parameters. So an existing commitment is not altered by a later upgrade.
- **The contract gives the method; it does not custody or execute (article 10).** An executor applies the same mathematics to fixed parameters without requiring per-trade EVM calls. So R1 needs no wrapped-BTC bridging and no extra EVM gas per trade.
- **The rules belong to no single application (article 10).** Any application infrastructure can reuse the same rules to execute and account for an asset's fixed parameters; AiBTC is the first application infrastructure built on them. So execution is open, which is what open programming means.
- **The rule fee takes effect only after graduation (article 02).** Before graduation only the 0.5% platform fee applies, and the graduation-triggering trade still uses the pre-graduation rule. So during launch everyone faces the same base fee.
- **The rule fee has only two destinations (article 06).** All of it goes to buyback, or all of it goes to the creator, chosen at creation. So where each rule fee went can be checked against the parameters.
- **A reserved directory of 15 entries (article 08).** These names state possible future topics. They are in the text so that the direction is public.

## 6. Check it yourself

- Full rule text: `inscriptionText()` on contract `0xed976e7b95d099c60318ef848c73d584ee5eb08a`; its fingerprint: `INSCRIPTION_TEXT_SHA256`.
- The same address is deployed on Ethereum, BNB Chain and Base: [Etherscan](https://etherscan.io/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code) · [Basescan](https://basescan.org/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code) · [BscScan](https://bscscan.com/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code).
- Which rule an asset uses: read the parameter line in its genesis root transaction.
- Any single trade: in the AiBTC explorer, click "Copy proof" on that record and give it to your AI.
