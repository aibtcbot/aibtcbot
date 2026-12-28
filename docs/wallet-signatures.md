# AIBTC Wallet Signatures & Public Proofs

**Know what you sign and what it authorizes.**

This guide covers wallet connections, sign-in messages, trading authorization, transaction signing, withdrawals and public proofs.

AIBTC uses your wallet's connection and signing APIs. It does not ask you to enter or upload your seed phrase or private keys. Your wallet signs locally; the application receives public account information, message signatures, or signed transaction data.

```text
Connect a wallet   → Read public account information
Sign in           → Verify identity and start a session
Authorize trading → Grant specific in-app permissions
Sign a transaction → Approve a specific on-chain transaction
```

Values in `{braces}` are filled in for each request. Code excerpts show the relevant parts of the implementation, with unrelated context omitted.

## 1. Connecting your wallet

The application reads your Bitcoin address and network from the wallet you select. It checks that subsequent signing requests still belong to the same account. Some transactions also require a public key to verify the address or prepare a PSBT. A public key is not a private key.

New wallet registrations and supported withdrawal destinations use:

- **Taproot (P2TR):** Bitcoin mainnet addresses beginning with `bc1p`.
- **Native SegWit (P2WPKH):** Bitcoin mainnet addresses beginning with `bc1q`, identified by their actual script. Not every `bc1q` address is P2WPKH.

Connecting a wallet and signing a transaction are separate steps. A connection does not replace the approval required for a later signing request.

For example, the UniSat adapter requests a message signature through the wallet's existing API:

```ts
const signature = await provider.signMessage(
  input.message,
  "bip322-simple"
);
```

The call passes a message to the wallet and receives a signature. It does not read or export the user's private key.

Implementation reference: `apps/web/lib/wallet-adapters.ts`.

## 2. Signing in

Wallet sign-in uses **[BIP-322 message signing](https://bips.dev/322/)**. The platform creates a one-time challenge, your wallet signs the message, and the server verifies the signature against the address and challenge.

```text
Select your wallet and address
    ↓
Receive a one-time sign-in message
    ↓
Sign the message in your wallet
    ↓
The server verifies and marks the challenge as used
    ↓
Your platform session begins
```

The current sign-in message has this format:

```text
AIBRC Wallet Login

Domain: {domain}
Purpose: Sign in to AIBRC V1. This signature is not a transaction and does not authorize spending.
Address: {address}
Network: {network}
Wallet Type: {wallet_type}
Nonce: {nonce}
Expires At: {expires_at}
```

`Domain` identifies the site. `Address` and `Network` identify the account. `Nonce` is the random value for this challenge, and `Expires At` is the submission deadline. Sign-in challenges currently expire after **five minutes** and cannot be used again after a successful sign-in.

The server verifies the address, network, message, and signature:

```ts
const verification = await this.signatureVerifier.verifyMessage({
  address: wallet.address,
  network: wallet.network,
  walletType: wallet.walletType,
  message: input.message,
  signature: input.signature
});

if (!verification.valid) {
  throw new UnauthorizedException(verification.reason);
}
```

It also requires an exact match with the original challenge, checks that the challenge is unexpired and unused, and marks it as used within a database transaction.

**This message is not a Bitcoin payment transaction.** A successful signature establishes a platform session. Trading requires the relevant authorization described below. When an account is first registered through a wallet, that address is also recorded as its withdrawal destination. Binding a destination to an existing account uses a separate account-security confirmation.

Implementation references: `buildWalletLoginMessage()` and `verifyWalletLogin()` in `wallet-auth.service.ts`, and `btc-wallet-signature-verifier.ts`.

## 3. Trading permissions and trade confirmations

### Trade Session authorization

A Trade Session signature grants specific **in-app asset permissions**, such as creating a market, buying, selling, adding or removing liquidity, and claiming LP fees. It is not a Bitcoin payment signature, but it does authorize actions affecting your platform balances.

The current authorization message has this format:

```text
AIBRC Trade Session

Domain: {domain}
Purpose: AIBRC internal trade session authorization
Account Reference: {account_reference}
Wallet Address: {address}
Wallet Network: {network}
Wallet Type: {wallet_type}
Scopes: {scopes}
Nonce: {nonce}
Issued At: {issued_at}
Expires At: {expires_at}
This signature authorizes an AIBRC internal trade session.
It is not a Bitcoin transaction and cannot spend on-chain BTC.
```

`Scopes` lists the permissions requested for that session. The implementation supports:

```text
AMM_BUY / AMM_SELL
LAUNCH_BUY / LAUNCH_SELL / LAUNCH_CREATE
LIQUIDITY_ADD / LIQUIDITY_REMOVE
LP_FEE_CLAIM
```

The platform verifies the signature and the account's wallet binding. Protected requests check the session's permissions, expiry, and revocation status.

The message's `Expires At` field is the deadline for submitting that challenge. The issued Trade Session has its own expiry, returned in the session response. These are separate deadlines.

### Confirming an individual trade

The web application also asks your wallet to confirm individual buys and sells. The message identifies the market, side, input amount, minimum output, and relevant fee information. It begins with:

```text
AIBRC — confirm this web trade
Market name: {market_name}
Purpose: browser confirmation only; not authorization renewal or an on-chain transaction.
```

This signature is a browser confirmation. **It is not submitted as a per-order signature proof to the server, and it does not renew the Trade Session.** After confirmation, the page rechecks the active account and session, then submits the order with the selected protections. The server accepts the request based on its authorization and business rules.

Implementation references: `trade-session.service.ts`, `trade-session.types.ts`, `trade-session-authorization.ts`, and `trade-confirmation.ts`.

## 4. On-chain transactions: what your wallet signs

Deposits, Block Swaps, and AIBRC withdrawals involve real on-chain transactions. A **PSBT**—Partially Signed Bitcoin Transaction—contains transaction data for a wallet to inspect and sign. It does not contain the user's private keys.

| Action | Current signing flow |
| --- | --- |
| BTC deposit from a wallet | The wallet's transfer API handles payment confirmation, signing, and broadcast. |
| AIBRC deposit from a wallet | The wallet signs designated user inputs: DEFAULT for P2TR, ALL for P2WPKH. |
| Block Swap buy | There are two kinds of signature. Market price: the trade executes at the price at acceptance, and a later price move needs no new signature. Fixed price, used by the OKX mobile app: the trade executes only at the amount you signed; if the price has moved and it did not fill, submit again. The platform checks the complete transaction, then signs its own authorization input with DEFAULT. |
| Block Swap sell | Inspect the MOVE instruction, all seller inputs, token change, miner fee and net BTC proceeds. Check the signature mode for each input. [Worked example](guide/03-swap.md#linked-buy-sell) |
| AIBRC withdrawal | User inputs use DEFAULT or ALL. The platform checks the complete transaction, then signs its own authorization input with DEFAULT. |

These signature modes mean:

- **ALL (`0x01`):** commits to every output in the transaction, including its amount and destination script.
- **DEFAULT (`0x00`):** the default Taproot signature mode, which also commits to every output.
- **SINGLE (`0x03`):** commits to the output at the same index as the signed input. Market-price Block Swap buys use this mode without `ANYONECANPAY`.

**“ALL” refers to the outputs of this transaction, not all the assets in your wallet.** These are existing Bitcoin signature rules; see [BIP-341](https://bips.dev/341/).

The handshake adapter reads the input indices, addresses, and signature modes from the preview:

```ts
const toSignInputs = preview.wallet_sign_inputs.map(s => ({
  index: s.index,
  address: s.address,
  sighashTypes: [...s.sighash_types]
}));
```

It then calls the wallet's PSBT signing API:

```ts
result = await waitForWalletOperation(
  p.signPsbt!.call(selected, unsignedHex, {
    autoFinalized: false,
    toSignInputs
  }),
  local.signal
);
```

For a market-price Block Swap buy, the user's SINGLE signature does not, by itself, commit to every asset-delivery output. The platform also checks the complete transaction—including the asset instruction, inputs, amounts, destination scripts, and fees—before signing its own authorization input. Each party signs its own inputs in the same transaction.

For a Block Swap sale, the wallet can be asked to sign its delivery inputs with SINGLE or a mode that covers every output. With SINGLE, an input commits to the output at its own index. A signature on input #0 can therefore bind the MOVE instruction without binding a BTC payout at a different index. A fixed quote requires every seller input to cover all outputs. Check the requested mode and the returned signatures.

**Net BTC to the seller** equals the sum of outputs returning to the seller’s script minus the BTC value of the seller’s own inputs. Compare this net amount with the minimum. Do not count a returned input value as additional proceeds or deduct the miner fee twice. See the [confirmed sale and separate unsigned exercise](guide/03-swap.md#linked-buy-sell).

The output checks include:

```ts
transaction.outs.forEach((actual, i) => {
  const expected = template.outs[i]!;
  if (actual.value !== expected.value || !actual.script.equals(expected.script))
    fail("TRANSACTION_TEMPLATE_MISMATCH");
});
```

Implementation references: `handshake-wallet-psbt-adapter.ts`, `handshake-wallet-psbt.ts`, and `handshake-core.ts`.

## 5. Withdrawals: mutual signing and co-signing

### BTC withdrawal · Mutual signing

BTC withdrawal (mutual signing): the receiving address is authorized by the user's signature, and withdrawals pay only to that address; Atom Unit verifies, then signs.

The BTC withdrawal page displays the destination, total balance debit, estimated amount received, fee rate, and maximum miner fee. If a wallet is connected, it signs a message confirming these details before the page submits the withdrawal request.

The existing English confirmation message has this format:

```text
aibtc — confirm withdrawal
Browser confirmation only; not an on-chain transaction or authorization renewal.
Site: {origin}
Network: {network}
Wallet: {wallet_address}
Asset: {asset_label}
Destination: {destination}
Amount (total BTC balance debit, sats): {amount_sats}
Estimated received BTC: {estimated_received_sats} sats
Service fee: {platform_fee_sats} sats (included in total debit)
Miner fee rate: {fee_rate} sat/vB
Maximum miner fee (not the estimate): {maximum_miner_fee_sats} sats
The received amount is an estimate; the actual miner fee stays within the confirmed maximum.
Nothing is submitted before you confirm. The confirmed fee rate is retained while you wait.
```

This message signature stays in the browser. It confirms the request; it is not the user's on-chain signature on the final BTC payout transaction. The withdrawal flow handles the payout and records the transaction identity and outcome.

Implementation references: `withdrawal-confirmation.ts` and `withdrawal-confirmation-copy.ts`.

### AIBRC withdrawal · PSBT co-signing

AIBRC withdrawal and Block Swap (co-signing): the user's wallet and Atom Unit each sign their own inputs in the same Bitcoin transaction. Both withdrawal flows use the same [Atom Unit](atom-unit.md#withdrawals-and-signing).

```text
Review the asset amount, destination, and fees
    ↓
Your wallet signs the designated user inputs
    ↓
Atom Unit checks the transaction and signs its input
    ↓
The local Bitcoin Core node broadcasts and the TxID is recorded
    ↓
Chain confirmations and protocol results are tracked
```

Your wallet signs the inputs you provide. Atom Unit signs its authorization input. Before co-signing, it checks the submitted transaction and signatures against the original request and preview, including the recipient.

## 6. From authorization to execution and public proofs

**Your signature authorizes an action. Smart Covenant rules govern execution. The public ledger records the result.**

| Layer | What it does |
| --- | --- |
| Wallet signatures and session authorization | Establish identity, grant specific permissions, or approve an on-chain transaction. |
| Smart Covenant rules and execution code | Check amounts, fees, recipients, and state changes against the applicable rule version, parameters, and current state. |
| Public records and Merkle proofs | Commit to the published records and their order, with inclusion proofs and consistency material between checkpoints. |
| OTS and Bitcoin | Link a batch digest to a proof that it existed by a particular Bitcoin block. |

### How an action becomes a public proof

```text
The user authorizes an action
    ↓
AIBTC CORE executes the applicable rules
    ↓
The business result and pending event are saved
    ↓
A public record and event_hash are produced
    ↓
The record enters the global Merkle tree
    ↓
OTS anchors the checkpoint digest to Bitcoin
    ↓
Users and Agents can obtain the record and proof
```

For an AMM trade, the implementation captures the event in the same business transaction as the reserve update and fee handling. Published records include rule identifiers and disclosed execution data, such as:

- `rulesetHash` and `sourceRevision`: the rule-set and source-version identifiers.
- `formulaVersion` and `feePolicyVersion`: the formula and fee policy used for that record.
- `amountIn`, `amountOut`, and `feeBtcSats`: input, output, and fee amounts.
- `btcReserveSatsBefore` / `btcReserveSatsAfter` and `tokenReserveAmountBefore` / `tokenReserveAmountAfter`: the corresponding reserve changes.

These fields connect a record to the rules used to interpret it. Where the disclosed data is sufficient, a user or Agent can recompute the result using the same formula.

For example, the current AMM buy rules include this integer calculation:

```ts
const expectedOut = price.token * amountIn / (price.btc + amountIn);
```

`price` is the pricing state used for that trade. If pending Block Swap buys affected the quote, the record's additional pricing parameters must also be used. Fees and rounding follow the policy version recorded for that trade.

### Merkle proof v2

Public records are linked by hash and added to an RFC 9162 global Merkle tree. Each checkpoint commits to the tree size, root, log epoch, previous checkpoint digest, and other batch metadata. OTS then anchors the checkpoint digest to Bitcoin.

```text
Record → event_hash → inclusion path → treeRoot
                                         ↓
                         Checkpoint digest → OTS → Bitcoin
```

The explorer's **Copy proof** action provides the original record, inclusion path, checkpoint manifest, OTS file, and Bitcoin block information. When material for both an earlier and a later checkpoint is supplied, the corresponding append-only relationship can also be checked.

Use the Merkle proof to check the record's inclusion, OTS to trace its digest to a Bitcoin block, and the applicable trade formula to recompute the result.

One Bitcoin anchor can commit to a batch of trade records.

## 7. Cancellation, sign-out, and unknown outcomes

If you cancel before submission, the page stops that attempt and checks that any late signing response still belongs to the active account and request.

After submission or broadcast, check the result using the original request or transaction ID. If you close the page, sign out or hit a timeout, resume from the original request and check its status before sending another payment.

## 8. Reference verification script

This repository includes the existing reference script linked from the explorer:

[`proofs/aibrc-merkle-reference-v3.py`](../proofs/aibrc-merkle-reference-v3.py)

It uses the Python 3 standard library. No wallet connection, platform login, private key, or database access is required. It reads the local proof file you specify and makes no network requests.

### Usage

Use **Copy proof** on a record's detail page and save the complete text as `copied-proof.txt`. Then run:

```sh
python3 proofs/aibrc-merkle-reference-v3.py copied-proof.txt
```

You can keep the instructions preceding the JSON in the copied text. The script also accepts the corresponding JSON proof material directly.

### What it checks

- The record's fields and event fingerprint.
- The checkpoint manifest fingerprint and `checkpoint_digest`.
- The record's inclusion path against the checkpoint's Merkle root.
- The append-only relationship when both checkpoints and the consistency material are supplied.
- The OTS file's content fingerprint and the digest committed in its header.

For a complete proof copy that passes the applicable checks, the script prints:

```text
FINGERPRINTS_AND_MERKLE_MATCHED_OTS_BITCOIN_NOT_VERIFIED
```

This result confirms the record and manifest fingerprints and their Merkle relations. Next, follow the included **AiBTC Verification Method v2** to verify the Bitcoin anchor and recompute the supported trade calculations.

When checking a standalone inclusion or consistency bundle, success is reported as `MERKLE_MATCHED_ONLY`. Mismatched or invalid material produces an error result and a nonzero exit code.

### Version names

The user-facing documentation calls this **Merkle proof v2** and **AiBTC Verification Method v2**. The underlying checkpoint manifest is `AIBRC_CHECKPOINT_MANIFEST_V3`, while the complete copied-proof format is `AIBRC_EXPLORER_PROOF_COPY_V2`. The reference script retains its existing `v3` filename to keep these separate version identifiers accurate.

Use the accompanying SHA-256 file to check this download. The script accepts both LF and CRLF input files.
