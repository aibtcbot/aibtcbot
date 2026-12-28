# Audit & Open Source

The public AIBRC codec, reference indexer and verification tools let independent readers check published results. Running a verifier does not give it control of the application ledger or signing keys.

Verification moves from a conclusion on a page to a process you can check yourself.

## R1 Smart Covenant

- The full rule text is on-chain: inscriptionText() on contract 0xed976e7b95d099c60318ef848c73d584ee5eb08a returns it, and INSCRIPTION_TEXT_SHA256 returns its SHA-256 (R1 text, article 11). The contract has no write interface for changing rules or parameters.
- The same address is deployed on Ethereum, BNB Chain and Base. The Ethereum and Base explorers show the source as verified (Exact Match): [Etherscan](https://etherscan.io/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code) · [Basescan](https://basescan.org/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code); BNB Chain: [BscScan](https://bscscan.com/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code).
- [R1 contract automated scan (SolidityScan)](https://solidityscan.com/quickscan/0xed976e7b95d099c60318ef848c73d584ee5eb08a/etherscan/mainnet)
- R1 reference vectors and check script: [GitHub · aibrc-code/aibrc/reference/r1](https://github.com/aibrc-code/aibrc/tree/main/reference/r1).

## AIBRC protocol

- Public conformance vectors: 139 operation cases, 15 OP_RETURN extraction cases, 8 chain replay cases and 6 transaction fixtures. Run npm run vectors:check from the repository root: [aibrc.io/vectors](https://aibrc.io/vectors/).
- Agent Key (AIP-0001): 149 cases with a Python reference oracle. Run python3 reference/agent-key/reference.py.
- Delivery outputs (AIP-0009): [vectors file](https://github.com/aibrc-code/aibrc/blob/main/reference/delivery-output/vectors.json).
- Reference indexer: rebuilds balances from Bitcoin blocks, with a state hash at every height: [how to run it](https://aibrc.io/docs/run-indexer/).
- Open-source protocol codec: [GitHub · aibrc-code/aibrc](https://github.com/aibrc-code/aibrc) (MIT).

## Signatures

- Which signatures count: 19 authorization vectors covering witness shapes and sighash flags: [authorization-vectors.json](https://github.com/aibrc-code/aibrc/blob/main/vectors/authorization-vectors.json).
- Transfer signing reference page: build, sign and broadcast locally with UniSat or OKX Wallet. No account and no backend: [aibrc.io/sign](https://aibrc.io/sign/).
- Atom Unit: in a Block Swap, the user and Atom Unit each sign their own inputs of one Bitcoin transaction: [Atom Unit Protocol](https://aibtc.io/docs/atom-unit/) · [Wallet signatures](https://aibtc.io/docs/wallet-signatures/).

## Trade records

- Every public record enters a global Merkle tree (RFC 9162); each batch manifest is anchored to Bitcoin (OpenTimestamps).
- AiBTC Verification Method v2 gives the calculations: record fingerprint, Merkle inclusion and append-only history, Bitcoin anchor, trade amounts and fees, liquidity reserves.
- Open any record in the Explorer, copy its proof, and hand it to your Agent for independent computation.
- Reference verification script: [proofs/aibrc-merkle-reference-v3.py](../proofs/aibrc-merkle-reference-v3.py) and its [.sha256](../proofs/aibrc-merkle-reference-v3.py.sha256).
- Verification method and public endpoints: [docs/verification](../docs/verification/README.md).
