# Airdrop Address Lookup

<span translate="no">AiBTC</span> ecosystem genesis incentives: Bitcoin community airdrop

Conditions:

- Address holds <span translate="no">ORDI</span>, <span translate="no">SATS</span>, <span translate="no">RATS</span> or <span translate="no">DOG•GO•TO•THE•MOON</span>, or an NFT from <span translate="no">Bitcoin Frogs</span>, <span translate="no">Bitcoin Puppets</span>, <span translate="no">NodeMonkes</span> or <span translate="no">Taproot Wizards</span>
- Log in with it at aibtc.bot from November 25, 2026 to January 25, 2027 (UTC)

No forms. No DMs. Log in = registered.

The <span translate="no">AIBRC</span> protocol supports two address types: <span translate="no">Taproot</span> (bc1p…) and single-key <span translate="no">Native SegWit</span> (bc1q…). Addresses starting with 1 or 3 cannot receive the airdrop.

<span translate="no">Xverse</span> and <span translate="no">Phantom</span> sign in with the payment address. If your tokens or NFTs are on an <span translate="no">Ordinals</span> address (bc1p…), sign in with a wallet that can use that address, such as <span translate="no">UniSat</span> or <span translate="no">OKX Wallet</span>.

## 150 million AIBTC in airdrop rewards

Use the same listed address for all three activities. An address that appears on multiple lists counts once.

| Activity | Reward per action | Limit per address | Maximum reward |
| --- | ---: | ---: | ---: |
| Sign in to register | 1,000 AIBTC | ×1 | 1,000 AIBTC |
| Successfully launch a token | 1,000 AIBTC | ×1 | 1,000 AIBTC |
| Buy with Block Swap | 1,000 AIBTC | ×20 | 20,000 AIBTC |
| **Total per address** | | | **22,000 AIBTC** |

Each qualifying Block Swap buy must be at least **0.0001 BTC** and confirmed on Bitcoin. Each trade counts once.

**First come, first served.** Rewards are issued in the order qualifying activities are completed, until the 150,000,000 AIBTC pool is exhausted.

## Look up your address

<form id="airdrop-lookup">
  <input id="airdrop-address" type="text" placeholder="Enter a Bitcoin address" aria-label="Enter a Bitcoin address" aria-describedby="airdrop-result" maxlength="100" autocomplete="off" autocapitalize="none" spellcheck="false">
  <button type="submit" class="md-button">Look up</button>
</form>
<div id="airdrop-result" role="status" aria-live="polite" aria-atomic="true"></div>

<div hidden>
<template id="airdrop-invalid"><p>Enter a Bitcoin mainnet address.</p></template>
<template id="airdrop-loading"><p>Looking up…</p></template>
<template id="airdrop-unsupported"><p>This address type is not supported. The <span translate="no">AIBRC</span> protocol supports <span translate="no">Taproot</span> (bc1p…) and single-key <span translate="no">Native SegWit</span> (bc1q…) addresses. Addresses starting with 1 or 3 cannot receive the airdrop.</p></template>
<template id="airdrop-not-found"><p>This address is not on the list. Enter the address that holds your tokens or NFTs; some wallets show two addresses per account.</p></template>
<template id="airdrop-load-error"><p>The list could not be loaded. Please try again.</p></template>
<template id="airdrop-found">
  <strong>Eligible</strong>
  <p data-token="ordi">This address is on the <span translate="no">ORDI</span> holder list.</p>
  <p data-token="sats">This address is on the <span translate="no">SATS</span> holder list.</p>
  <p data-token="rats">This address is on the <span translate="no">RATS</span> holder list.</p>
  <p data-token="dog">This address is on the <span translate="no">DOG•GO•TO•THE•MOON</span> holder list.</p>
  <p data-token="bitcoin-frogs">This address is on the <span translate="no">Bitcoin Frogs</span> holder list.</p>
  <p data-token="bitcoin-puppets">This address is on the <span translate="no">Bitcoin Puppets</span> holder list.</p>
  <p data-token="nodemonkes">This address is on the <span translate="no">NodeMonkes</span> holder list.</p>
  <p data-token="taproot-wizards">This address is on the <span translate="no">Taproot Wizards</span> holder list.</p>
  <p>Log in at aibtc.bot with this address from November 25, 2026 to January 25, 2027 (UTC) to register.</p>
</template>
</div>

## About the list

The <span translate="no">AIBRC</span> protocol supports <span translate="no">Taproot</span> (bc1p) and single-key <span translate="no">Native SegWit</span> (bc1q) addresses, so the lists include only these. Addresses starting with 1 or 3 cannot receive the airdrop. [<span translate="no">AIBRC</span> account model](https://github.com/aibrc-code/aibrc/blob/main/docs/02-protocol-model.md)

- <span translate="no">ORDI</span>: 17,487 holder addresses at Bitcoin block 977366.
- <span translate="no">SATS</span>: 35,832 holder addresses at Bitcoin blocks 977985–977987.
- <span translate="no">RATS</span>: 13,650 holder addresses at Bitcoin block 977987.
- <span translate="no">DOG•GO•TO•THE•MOON</span>: 80,538 holder addresses at Bitcoin blocks 977366–977370.
- <span translate="no">Bitcoin Frogs</span>: 5,010 holder addresses at Bitcoin block 977987.
- <span translate="no">Bitcoin Puppets</span>: 5,875 holder addresses at Bitcoin blocks 977987–977992.
- <span translate="no">NodeMonkes</span>: 4,420 holder addresses at Bitcoin block 977987.
- <span translate="no">Taproot Wizards</span>: 1,238 holder addresses at Bitcoin block 977987.
- The lists and their SHA-256 are published in this repository. Anyone, and any Agent, can check them.
- The lookup runs in your browser.
