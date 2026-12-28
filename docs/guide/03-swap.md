# 03 AIBTC Swap

Hybrid DEX Engine

### One pool, two Swaps

Block Swap supports buying and selling AIBRC in graduated markets directly from an external wallet, with no deposit first.

Instant Swap: Built for Agent interaction. Uses the available balance of the AiBTC account; deposit first if it is not enough.

Block Swap and Instant Swap serve different needs. They share the market and its pricing base, but differ in source of funds, authorization, where the asset lands and how confirmation works. Pending-aware pricing, layered confirmation and dynamic limits let the two routes work together at their different speeds. The technical principle is a deterministic state machine (FSM): Block Swap and Instant Swap are two valid event inputs (event triggers) to the same state machine. Once the order of events is fixed, the output state is unique, so both routes share one pool without forking.

```text
                         Same AIBRC market
                                │
              ┌─────────────────┴─────────────────┐
              ▼                                   ▼
 Block Swap                               Instant Swap
 Wallet BTC or AIBRC → PSBT co-signing    Deposit if needed → account balance
 │                                        │
 AIBRC or BTC → linked wallet             Buy or sell → CORE updates balances
 Delivered at 1 confirmation              Optional withdrawal
 Pooled at 2 confirmations
 │                                        │
              └─────────────────┬─────────────────┘
                                ▼
                    One pool · shared pricing
```

### How the trading routes compare

| Trading route | How you trade | Where it completes |
| --- | --- | --- |
| **AiBTC Block Swap** | Buy or sell from your Bitcoin wallet and sign a PSBT. Your keys stay with you. | Bitcoin L1 · Swap at 1 block · Pool entry at 2 |
| **AiBTC Instant Swap** | Use your AiBTC balance. Fills in seconds with no Bitcoin network fee per fill. | Your AiBTC account |
| **Uniswap v2, v3 and v4** | Swap against an on-chain liquidity pool with your wallet. | The pool's network |
| **Peer-to-peer listings** | Pick an offer and trade with the seller. | The transaction for that offer |

[Uniswap AMM overview](https://developers.uniswap.org/docs/get-started/concepts/how-uniswap-works)

## 3.1 Choose Your Route {#c3-s1}

### Block Swap · Your wallet takes part directly

For users who want to buy and sell straight from an external wallet, with the BTC or AIBRC they receive staying in their linked wallet.

- Funds: BTC or AIBRC in your external wallet, with no deposit to AiBTC first
- Direction: buy and sell
- Available for: graduated AIBRC markets
- Authorization: wallet handshake, PSBT construction and co-signing by both sides
- Asset goes to: your linked external wallet
- Network fee: on a buy, your wallet pays the network fee for that Bitcoin transaction; on a sell, the fee comes out of the BTC you receive

During the bonding-curve stage, trade with Instant under curve rules; un-graduated AIBRC can't be withdrawn. After graduation the market moves to the V2 liquidity pool, and Block Swap and protocol withdrawal open.

You can sell through Block Swap too: swap the AIBRC in your wallet for BTC in one Bitcoin transaction, and the BTC goes straight to your wallet. The trading page and asset page show how much you can sell.

To sell AIBRC from your wallet with Instant, first deposit it into your account through the AIBRC deposit flow.

### Instant Swap · Built for Agent interaction

For users who already hold BTC or AIBRC on AiBTC and want to trade continuously or rebalance.

- Funds: available balance in the Atom Unit Protocol; deposit first if it is not enough
- Direction: buy and sell
- Result: BTC and AIBRC balances in your account are updated
- Execution: by AIBTC CORE, with no block wait per trade
- Network fee: no Bitcoin network fee per instant fill

## 3.2 Instant Swap & Deterministic Execution {#c3-s2}

With Instant, AIBTC CORE handles quoting, execution and account updates. You don't build, sign and broadcast a Bitcoin transaction for every trade, so you can keep trading from one account.

### Buy

Choose an asset, enter the BTC to spend, check the estimated amount, trading fee and price protection, then confirm and submit.

```text
Available BTC
    │ Get quote · check fees & minimum received
    ▼
Submit trade
    │ AIBTC CORE verifies & executes
    ▼
BTC deducted → AIBRC credited to your account
```

### Sell

Enter the AIBRC amount to sell, check the estimated BTC, fees and price protection, then confirm and submit.

```text
Available AIBRC
    │ Get quote · check fees & minimum received
    ▼
Submit trade
    │ AIBTC CORE verifies & executes
    ▼
AIBRC deducted → net BTC credited to your account
```

### Minimum Trade Size

- Standard buy: at least 1,000 sats in total (0.00001 BTC)
- Standard sell: BTC output before fees of at least 1,000 sats
- Minimum sell amount: varies with the current quote, not a fixed token count
- Creator first buy: separate rule, minimum 2,000 sats

Execution in Seconds

Instant separates trade execution from Bitcoin confirmation, giving trading in seconds without waiting for a block on each trade.

"Instant" here means execution of account trades, not instant confirmation on Bitcoin mainnet. Actual response depends on the network, service load and order state; the order result and balance update are what count.

Deterministic Execution

Quotes and fills are computed from explicit reserves, fee rates and your constraints, with amounts handled as integers in each asset's smallest unit. After you submit, the system re-checks balance, market stage, trading authorization and price protection, and applies the account changes once all are met.

```text
In-account trades
    └─ Quote & authorization → execution checks → balances updated
On-chain deposits, withdrawals & Block Swap
    └─ Bitcoin transaction → block confirmation → protocol checks & delivery
```

Execution and on-chain confirmation each do their own job, so frequent trading doesn't pay the repeated wait and network cost of going on-chain every time.

## 3.3 Wallet Handshake & Single-transaction Swap · Block Swap {#c3-s3}

The following example shows a wallet purchase with BTC.

The BTC payment and AIBRC delivery instruction go into the same Bitcoin transaction.

```text
Your external wallet                    Atom Unit
    │                                       │
BTC payment & network-fee inputs        Atomic Swap Unit & protocol authorization inputs
    │                                       │
Wallet handshake · check the quote      Checks rules, limits & price protection
Sign the PSBT locally                   Co-signs
    │                                       │
    └───────────────────┬───────────────────┘
                        ▼
           One Bitcoin L1 transaction
             ├─ User BTC & node authorization inputs
             ├─ BTC payment & fee outputs
             ├─ AIBRC CREATE delivery instruction
             └─ Delivery output for the linked wallet (#2)
                        │
                        ▼
         Broadcast · await confirmation
```

### Core Mechanisms

### Handshake

The system quotes from the current effective reserves and checks the swap amount, estimated tokens, receive address and fee breakdown. Once the request is admitted, it locks the matching Atomic Swap Unit and the AIBRC amount to be delivered, so signing and execution proceed on consistent terms.

### PSBT · Partially Signed Bitcoin Transaction

The transaction is built together using the standard PSBT format. You check the payment, fees and receive details in your wallet's transaction preview and sign locally; your private key never goes to the platform.

### Co-signing

AIBRC withdrawal and Block Swap (co-signing): the user's wallet and Atom Unit each sign their own inputs in the same Bitcoin transaction.

Broadcast: outside Atom Unit, by the local Bitcoin Core node.

Co-signing here means each side signs its own inputs in the same transaction. It is not one 2-of-2 multisig script holding all inputs.

### Block Swap PSBT structure

```text
Block Swap: single-transaction atomic swap. Market-price buy example with one payment input (version 2, locktime = the block before the start height, sequence 0xfffffffe)

Inputs
  #0  330 sats at the asset's protocol address (atomic Swap unit)   protocol signature  SIGHASH_DEFAULT  0x00
  #1  BTC from the user's wallet                                   user signature      SIGHASH_SINGLE   0x03

Outputs
  #0  OP_RETURN  AIBRC delivery instruction: asset, amount N -> output #2
  #1  change -> user                              <- the user's 0x03 signature binds this one output
  #2  330 sats -> the user's registered wallet (receives the AIBRC)
  #3  payment X sats -> AiBTC receiving address
  #4  330 sats -> protocol address (the next atomic Swap unit)
                                                  <- the protocol's 0x00 signature binds all inputs and all outputs
```

- User signature 0x03: signs the user's own BTC input; binds all inputs and the user's own change. It does not bind the amount N.
- Protocol signature 0x00: at acceptance, N is set from the pool at that moment. Atom Unit verifies, then signs the protocol input, binding all inputs and all outputs.
- The wallet and Atom Unit sign their respective inputs. Check [Bitcoin confirmation and AIBRC execution](https://aibrc.io/docs/05-cross-protocol/#settlement-conditions-four-separate-questions) separately.
- There are two kinds of signature. Market price: the trade executes at the price at acceptance, and a later price move needs no new signature. Fixed price, used by the OKX mobile app: the trade executes only at the amount you signed; if the price has moved and it did not fill, submit again. The 0x03 signature still fixes the most BTC that can leave the user's wallet, because all inputs and the change output are bound.
- Why the protocol cannot set N freely: N must follow the public pool state and rules at acceptance. The transaction and the pool records are public, so any indexer or AI can recompute N from the same TxID and show a deviation.

### Swap in One Bitcoin Transaction

On a buy, the BTC payment and the AIBRC delivery instruction go into the same transaction, instead of payment and token delivery as two separate transactions. Delivery must still satisfy AIBRC protocol rules; being signed or broadcast alone does not make it complete.

### Buying · Requirements & Where Assets Go

Connect and confirm your linked wallet → enter the BTC amount → check quote & fees → sign in wallet → Atom Unit co-signs → Bitcoin Core broadcasts → delivered on-chain

- Minimum swap: 10,000 sats (0.0001 BTC)
- Wallet funds: besides the swap amount, keep BTC for the network fee and the transaction outputs
- Receiving: AIBRC is delivered straight to your linked external wallet address
- Account view: your on-platform AIBRC balance does not increase as well

Ordinary AIBRC balances belong to the address. Under [AIP-0009](https://aibrc.io/proposals/AIP-0009-delivery-output/), a current Block Swap buy assigns tokens to a delivery output (output #2 in the AiBTC buy template). Those tokens can be used for a Block Swap sale. An ordinary spend of the output returns the units to the original owner’s address balance.

For a guest buy, identify the BTC payment by TXID and output index. Verify the spending transaction is the Swap for the intended recipient. Decode its instruction locally. Use the Swap TXID for independent AIBRC verification. Report Bitcoin confirmation, instruction quantity, applied allocation and AiBTC accounting separately. [Check one payment](https://aibtc.io/docs/build-tools/#verify-one-swap)

**Historical buy before AIP-0009.** This example uses the earlier TRANSFER instruction. For current buys, check CREATE and the actual delivery output. TxID [a080349099cb3246d10316f79534dfc57930198305ea51abbe52dfec56096e18](https://mempool.space/tx/a080349099cb3246d10316f79534dfc57930198305ea51abbe52dfec56096e18) is in Bitcoin block 978649. For the BTC payment, check zero-based output #3 for 120,177 sats. For asset delivery, decode the AIBRC Transfer in the OP_RETURN at output #0. The asset locator (976766, 811) identifies AIBTC, and the instruction allocates 7,710,351,452,608 base units (77,103.51452608 AIBTC) to output #2. [AiBTC Explorer record 2861](https://aibtc.bot/explorer/events/2861?logEpoch=6add723c-dc3a-46b1-aa01-8f001207afe8) records the same TxID and amounts.

### Follow a buy into a sale {#linked-buy-sell}

These are two mainnet transactions for the same asset. Each swap has its own TXID. To link them, match the previous transaction ID and output index in the sale. Input and output indexes start at zero.

| Check | Public record | Bitcoin evidence |
| --- | --- | --- |
| Buy | [Record 5214](https://aibtc.bot/explorer/events/5214?logEpoch=6add723c-dc3a-46b1-aa01-8f001207afe8) shows 20,000 sats paid. | [Buy in block 981,783](https://mempool.space/tx/cb425a249c7ae90725cfe491e9dda32ac8981879284814c2aabaa974ebaa9d62). CREATE specifies 22,249.83790220 AIBTC for output #2. |
| Sell | [Record 5218](https://aibtc.bot/explorer/events/5218?logEpoch=6add723c-dc3a-46b1-aa01-8f001207afe8) shows 9,804 sats before the miner fee. | [Sale in block 981,785](https://mempool.space/tx/1fe8760e0cb8ee0fe868552aa00194486f49d0f46b4aa8b01801af86669c7b77). Input #0 spends the buy’s output #2. MOVE specifies 11,124.91895110 AIBTC for each of two legs. |
| Wallet net | 9,804 − 780 = 9,024 sats | The miner fee is 780 sats. Output #2 returns the seller’s original 330 sats. Output #3 pays another 9,024 sats. |

**What to inspect in the sell PSBT**

The layout below comes from the confirmed transaction. The final Bitcoin transaction does not preserve every field from the original PSBT preview.

```text
Input  #0   Seller’s delivery output      330 sats   ← output #2 from the buy
Input  #1   BTC funding input          11,636 sats
Output #0   OP_RETURN                       0 sats   MOVE instruction
Output #1   Receiver                      330 sats   Sold units to ordinary balance
Output #2   Seller                        330 sats   Token change to a new delivery output
Output #3   Seller                      9,024 sats   BTC proceeds
Output #4   BTC payer                   1,502 sats   BTC change
```

This sale has token change. The position of the BTC payout can vary with the number of delivery inputs and the change layout. Sum the BTC outputs returning to the seller’s script and subtract the seller’s BTC inputs. Compare that net amount with the required minimum.

Check the signature mode of each input. SINGLE commits to the output at the same index. If the seller used SINGLE on input #0 alone, it would bind the MOVE instruction at #0 without fixing the BTC amount at #3. A fixed quote requires all seller inputs to commit to all outputs. In this example both Taproot inputs have a single 64-byte key-path signature using DEFAULT, which covers all outputs. Check other transactions individually.

**Evidence boundary.** The figures come from public records, Bitcoin inputs and outputs, and decoded instructions. Verify the original CREATE with [get-transfer](https://aibrc.io/docs/run-indexer/). Replay MOVE against the pre-sale state under [AIP-0009](https://aibrc.io/proposals/AIP-0009-delivery-output/). A MOVE can allocate less than requested. Report independently verified delivery only after checking the actual allocations.

The [unsigned PSBT exercise](../verification/block-sell-regtest.psbt.txt) uses synthetic Regtest data and fictional outpoints, separate from the mainnet example. Decode offline only. Do not sign or broadcast. The inputs are 330 and 12,000 sats. The outputs are 0, 330, 330, 9,000 and 1,800 sats in order. The fee is 870 sats. The two MOVE legs specify 125,000,000 and 75,000,000 atomic units.

## 3.4 Layered Settlement {#c3-s4}

### Delivered at 1 confirmation · Pooled at 2

Block Swap splits asset delivery to you and AMM reserve accounting into two confirmation stages, drawing a clear line between delivery and pool settlement.

```text
Transaction co-signed & broadcast
    │ Propagating or in the mempool
    ▼
1st Bitcoin block confirmation · 1-Conf
    ├─ Transaction in a block
    ├─ AIBRC protocol index confirms validity
    └─ Asset delivery to your linked wallet confirmed
    │
    │ The BTC may still be pending pool entry
    ▼
2nd Bitcoin block confirmation · 2-Conf
    ├─ AMM reserves & fees recorded
    └─ Moves from pending to confirmed reserve
```

### Why two stages?

Valid asset delivery is recognized at 1 confirmation, so you get the on-chain asset promptly. The corresponding BTC formally enters the AMM reserves at 2 confirmations, adding a confirmation buffer to pool accounting against short reorgs.

This does not mean 2 confirmations rule out every reorg risk, and "the wallet has received the asset" is not the same moment as "the BTC is formally in the pool".

Bitcoin block intervals vary naturally. Congestion, fee rates, chain reorgs and index sync can all affect waiting time. The system tracks status by the original transaction hash; don't pay again just because the page hasn't refreshed yet.

## 3.5 Pending-aware Pricing {#c3-s5}

When Block Swap and Instant Swap share one market, a key problem arises: some swaps are already validly pending settlement, but their BTC isn't yet formally in the AMM. If later trades still quoted only from the old reserves, they would ignore the market change those swaps cause.

With pending-aware pricing, AiBTC records confirmed reserves and valid pending effects separately and uses both to compute later quotes.

```text
Confirmed Reserve
    │
    ├─ Plus net BTC effect of valid pending swaps
    └─ Minus the AIBRC amount of those swaps
    │
    ▼
Effective Reserve
    │
    ├─ Used for later Instant quotes
    └─ Used for later Block Swap quotes
When a swap meets the pool-entry conditions
    │
    ▼
Its pending effect is removed and the confirmed reserve updated
No swap is counted twice
```

### Linking the Two Tracks

Swaps that qualify for pending accounting enter the effective reserve, so later trades reflect swaps already accepted instead of a price that ignores them.

Counting toward quotes does not mean the funds have settled on-chain; a request that only reached the preview stage does not change the effective reserve either.

This mechanism links the different speeds of instant execution and block confirmation. Sharing one market doesn't mean different times or routes always get identical quotes; the current valid quote is what counts.

## 3.6 Atomic Swap Units & Dynamic Limits {#c3-s6}

Block Swap manages concurrent execution and unconfirmed exposure with three indicators: Atomic Swap Units, the dynamic limit and pending BTC. Each answers a different question; none replaces another.

### ① Atomic Swap Unit

Each asset starts with a target of 25 Atomic Swap Units. A unit manages a renewable protocol authorization resource: submission occupies it, and confirmation checks restore it. The target can be adjusted through the admin console based on market cap, liquidity and demand, by preparing and approving an expansion plan. This does not mean a market-cap-driven automatic expansion strategy is already enabled.

The main figure shows pending resource usage as total units minus available units, without a denominator. The current target limit is shown in the information tooltip:

- 0: no units shown in use
- 1: one unit shown in use
- 2: two units shown in use

This figure reuses resource availability: maintenance, disabled units and units not yet ready can also contribute to the difference. It is not an independent count of on-chain orders. When the target changes from 25 to 50, the figure still uses total minus available, and the tooltip limit changes to 50. A higher target does not mean the new units are already confirmed and available. Admission still depends on unit availability, the dynamic limit, the AIBRC available in the pool and your own order status.

### Atomic Swap Unit Recovery

After the matching transaction confirms and the successor authorization input passes validity and unspent checks, the Atomic Swap Unit can take orders again. Atomic Swap Units don't all reset with every new block, and recovery does not mean every resource of the original order has been finally released.

Each user is also limited per asset by orders in progress. If a swap is already processing, check that order first; a free Atomic Swap Unit elsewhere is no reason to submit again.

### ② Dynamic Swap Limit

Calculate buys and sells separately. Each direction starts with 20% of the confirmed BTC reserve. Subtract only the pending amount for that direction. The example below covers one direction.

```text
Limit left now
    = Confirmed BTC reserve × 20%
    − Pending amount in the same direction
```

### Example

Confirmed BTC reserve: 1.00 BTC

Limit base: 0.20 BTC

Currently not yet in a block: 0.08 BTC

Left for new requests: 0.12 BTC

Usage counts the gross swap amount, not net principal after fees. What you can actually submit is still bounded by Atomic Swap Units, the AIBRC available in the pool, your order status and the latest quote.

### When is the limit released?

Once a swap is first seen in a block, it leaves the not-yet-in-block usage, freeing limit for later requests.

### ③ Pending BTC

BTC already counted as pending pool entry but not yet formally recorded in the AMM; shown to track settlement progress.

### Why do pending BTC and limit usage differ?

```text
The same transaction
    │
    ├─ First seen in a block
    │    └─ Leaves not-yet-in-block limit usage
    │
    └─ Reaches 2 confirmations & is recorded
         └─ Moves from pending to confirmed reserve
```

So a swap may already have freed limit for new requests while still showing in pending BTC.

Before ordering, check all three: is an Atomic Swap Unit available, is the swap limit enough, and do you already have an order in progress? No single indicator guarantees a fill.

## 3.7 Trading Fees {#c3-s7}

Swap fees consist of the base trading fee, the covenant rule fee and the Bitcoin network fee. BTC needed for transaction outputs is shown separately, not lumped into platform fees.

### Base Fee

- Base rate: 0.5% (50 bps)
- Buy or BTC → AIBRC swap: the fee comes out of the gross input; the net principal sets the swap amount
- Sell: BTC output before fees is computed first, then the fee is deducted to settle net BTC

### Covenant Fee

If the asset chose the R1 Tax Covenant at launch, an extra rule fee applies after graduation at the parameters fixed at creation; no extra fee during the bonding-curve stage.

- Rate range: 0–5%
- Step: 0.1%
- Active from: after graduation
- Fee goes to: system block buyback or creator earnings, per the asset's rules

For example, a 0.5% base fee plus a 2% R1 rule fee makes a 2.5% total trading fee. This excludes Block Swap network fees and BTC needed for transaction outputs.

### Network Fee

Instant runs in the account state machine and does not broadcast a Bitcoin transaction per fill, so there's no on-chain network fee per trade.

Block Swap broadcasts a Bitcoin mainnet transaction. On a buy, your wallet pays the network fee. On a sell, the fee comes out of the BTC you receive.

- Default suggested rate: recommended fast rate +1 sat/vB
- Minimum rate: 2 sat/vB
- Estimated network fee: estimated transaction size in vB × confirmed rate

"+1" adds 1 sat per virtual byte to the rate; it is not a flat extra 1 sat per transaction.

Once you confirm a custom rate, the system won't raise it automatically if the recommended rate goes up later. A rate that is too low may mean a longer wait or fail submission checks; the result of that attempt is what counts.

```text
Block Swap buy · wallet spend
    ├─ Gross swap amount
    │    ├─ Net swap principal
    │    ├─ 0.5% base trading fee
    │    └─ Applicable R1 covenant fee
    ├─ Bitcoin network fee
    └─ BTC needed for transaction outputs
```

Before signing, check the payment, each fee, receive details and change. Change is an output returned to your wallet, not a platform charge.

## 3.8 Quotes, Price Impact & Slippage {#c3-s8}

### Estimated Received

The amount you're expected to receive, computed from the current effective reserves, trade size and fees. It is not an unconditional promise; execution must still meet this quote's and authorization's conditions.

### Price Impact

How far your order's own size moves the average execution price from the pre-trade reserve price. The larger the trade relative to pool reserves, the larger the impact usually is.

Price impact comes from the trade itself changing reserves. It is not a fee, and not the slippage caused by other trades while you wait.

### Slippage

The gap between the quote you saw and the actual result, caused by other trades, reserve changes or pending-state changes between viewing the quote and execution.

### Minimum Received

With price protection on and a tolerance set, the system computes the minimum receive from the quote as a constraint on this trade. Amounts are integers in each asset's smallest unit.

Estimated receive: 10,000 tokens

```text
Price protection: 1%
Minimum receive: 9,900 tokens
    │
    ├─ Actual amount ≥ 9,900 tokens
    │    └─ Protection met; other fill conditions still checked
    │
    └─ Actual amount < 9,900 tokens
         └─ No fill below that floor
```

Price protection constrains this fill's result; it does not protect your principal or future market prices.

### Turning Price Protection Off

With it off, the system sets no non-zero minimum receive floor. The estimate can no longer be read as a guaranteed minimum; balance, limits, authorization and other conditions still apply.

### Re-quoting

When a quote expires or conditions change, review the updated quote. A refreshed quote on the page does not create a new order, and never loosens the original order's minimum receive.

## 3.9 Market Data & Holdings {#c3-s9}

### Price

Shows the last trade price in sats per token, convertible to USD at the BTC reference price. A USD display does not mean a separate USD pool exists.

The last price is a market reference; actual buys and sells follow the quote generated after you enter an amount. It doesn't mean any size can fill at that price.

### Market Cap

```text
Market cap = Last price × Fixed total supply
```

For an asset with a 1 billion supply, it's computed on that 1 billion. Market cap is a valuation metric — not the BTC in the pool, and not what all holders would get by selling at once. For a fixed-price launch, market cap before graduation shows the BTC raised so far; after graduation it follows the formula above.

### Volume

Trading size counted into market data over the period. Volume shows activity; it is not net inflow and not current liquidity.

### Candlestick

Open, high, low, close and volume summarized per time interval, for viewing trading history.

Intervals: 1m / 5m / 15m / 1h / 4h / 1d.

Historical candles don't predict future prices and are not a quote for the next trade.

### My Holdings

```text
Total holdings in your AiBTC account
    ├─ Available balance
    │    └─ For actions allowed by the current stage & conditions
    │       Un-graduated AIBRC can't be withdrawn
    │
    └─ Locked balance
         └─ Until the related action completes or the rules release it
Holdings in your linked external wallet
    └─ AIBRC and other on-chain assets delivered by Block Swap
         └─ To sell with Instant, deposit the AIBRC first
```

Holding value is quantity × market price, not the net proceeds of selling everything. Real sell results are also bounded by price impact, fees and available reserves.

LP shares and their lock status are shown separately under liquidity rules, not mixed with ordinary token balance locks.

### Market Change & Your P&L

24h change reflects the market price move, not your holding's return. Your P&L needs your buy cost, trading fees, sell history and current holdings.

### Data Updates

Market data updates as new data arrives, and you can refresh manually. On-chain confirmation, protocol indexing, market aggregation and account balances are separate stages, so not every metric changes at the same moment.

When data is delayed or unavailable, read the page status; missing data is never a zero price, zero volume or zero assets.

## 3.10 Order Status & Recovery {#c3-s10}

### Instant Status Flow

```text
Submit order
    │
    ▼
Waiting → AIBTC CORE executing
                │
                ├─ Filled → balances updated
                ├─ Clearly not filled → handled per actual charge & lock
                └─ Result pending → check the original order
```

### Block Swap Status Flow

```text
Quote & handshake
    │
    ▼
Wallet signs → Atom Unit co-signs → Bitcoin Core broadcasts
                                           │
                                           ▼
                              Awaiting block confirmation
                                           │
                                           ▼
                                1 conf: asset delivered
                                           │
                                           ▼
                              2 conf: recorded in the AMM
```

### Signing, Broadcast & Confirmation

Signed is not broadcast, and broadcast is not in a block. A transaction gets on-chain confirmation only once it's in a block, and delivery still needs the protocol validity check.

Use the original order and transaction hash to track progress, including after a page timeout. Check the original payment's status before sending another.

### Idempotent Recovery

The system checks results against the original request ID, keeping retried queries tied to the original order instead of creating a new trade after a single network timeout.

Recovery keeps the original trade constraints: it never raises the charge, and never lowers the minimum receive.

### Exceptions

- Quote expired: get a new quote, check it, then confirm.
- Too many pending block swaps. Try again shortly.
- Order already in progress: handle or check the original order first.
- Wallet signing failed: check the wallet and the original request to see whether a transaction was created.
- Broadcast but unconfirmed: track the original transaction; don't pay again.
- Result unknown: check the original order first; don't resubmit as if it failed.

An order that was never charged needs no "refund"; any lock or charge that did happen is handled from the original order's facts and the recovery rules.

## 3.11 A Bitcoin L1 Trading Base for People & Agents {#c3-s11}

Dual-track Swap isn't just two trade buttons on one page; it lets different ways of using assets work together under one market and public rules.

For traders: one route for wallet delivery on Bitcoin L1, one built for Agents and continuous trading

To pay straight from your wallet's BTC and receive the asset at your linked address, use Block Swap. One wallet handshake puts the BTC payment and AIBRC delivery instruction in a single Bitcoin transaction.

To trade continuously and rebalance, use Instant and skip the per-trade on-chain wait and network fees.

You don't have to pick speed or on-chain delivery once and for all; choose the route by what each action is for.

For the ecosystem: one core market that keeps connecting apps

The AIBRC root asset carries core trading and liquidity, while same-root protocols and external apps keep room to grow. We want new ecosystem exploration to connect with the existing market and community, instead of scattering assets and depth with every new direction.

Pending-aware pricing links the two trading routes, and covenant rules tie fee distribution to asset rules. Trading fees follow the relevant stage and covenant, supporting liquidity providers, creator earnings and community building.

For future Agents: from understanding intent to independent verification

Structured quotes, explicit fee rates, dynamic limits and minimum receive give Agents computable terms for understanding a trade.

In the future, you'll state a trading goal; your personal Agent helps check the route and fees and prepares a preview, and you give the authorization. After execution, the Agent can use the full execution record, Bitcoin on-chain data and timestamp proofs to check that the result follows the public rules.

```text
Your trading intent
"Use 0.05 BTC, 1% price protection, deliver to my wallet"
    │
    ▼
Personal Agent · Claude / Codex / OpenClaw
    ├─ Reads the open market & limit data
    ├─ Checks quote, price impact & fees
    └─ Computes minimum receive, prepares the preview
    │
    ▼
You keep final authorization
Check the terms → sign the PSBT in your local wallet
    │
    ▼
Protocol execution & on-chain delivery
Co-sign & broadcast → delivered at 1 conf → pooled at 2
    │
    ▼
Result verification
Execution record + protocol rules + Bitcoin data
Checked against timestamp proofs
```

Timestamp proofs help show that data existed at a point in time; they don't by themselves prove each fill correct. A full recomputation still needs the records and rules.

Agent interaction and independent verification are evolving directions; they don't mean every interface or automatic trading permission is open to any third-party Agent today. Your authorization remains the boundary of execution.

Connect account trading to on-chain value, connect wallet authorization to a shared market, and let people and Agents take part in the Bitcoin ecosystem in one asset language

## 3.12 Block Swap: what happens if a transaction is replaced (RBF), double-spent, or hit by a reorg? {#c3-s12}

One Bitcoin transaction carries the BTC payment and AIBRC instruction. Use its TXID to verify Bitcoin inclusion and signature coverage, then replay the AIBRC state to check actual delivery. Report the application ledger entry separately.

### 1. Funds and assets

After a reorganization, check the transaction on the new canonical chain and replay the allocation. If a required asset leg fails, do not report a completed atomic exchange.

### 2. Replacement or double-spend

A conflicting spend can replace an unconfirmed transaction. If the conflict confirms on the canonical chain, the original transaction cannot settle there. Check the replacement’s outputs and fees before taking another action.

### 3. A market game, not an attack on the protocol

An unconfirmed Block Swap is a public on-chain transaction that anyone can observe. No one can know when the next Bitcoin block will be mined. A transaction can be replaced, and the original can equally be accelerated; miners decide which one confirms. Price moves caused by unconfirmed transactions are part of the open market game, and each user makes their own judgment.

### 4. The initial 20% limit

Block Swaps not yet in a block are capped at 20% of the confirmed BTC reserve, buys and sells counted separately. The limit addresses swaps that are submitted and then cancelled, and bounds their effect on quotes. 20% is the initial value. The ratio will later follow market conditions and be decided by community proposals. Instant Swap is not subject to this limit.

### 5. Reorgs

Delivered at 1 confirmation · pooled at 2, adding a confirmation buffer to pool accounting against short reorgs. A transaction that returns to unconfirmed continues as the original transaction once it confirms again. If a conflicting transaction confirms instead, see point 2. Status is tracked by the original transaction hash; don't pay again.

### 6. Price protection

A fixed-price signature executes only at the amount you signed.

## What we are exploring

Our aim is open programming and covenants on Bitcoin, built for AI: rules that are public and fixed, execution that is open, and results that any person and any AI can recompute. We respect what AI can do. AiBTC is designed for machines from day one; AI is a verifier today, an executor within its user's authorization next, and in time an on-chain agent. And we keep asking how each part can depend less on any single party, moving step by step toward more decentralization. The items below are examples of that exploration, not the end state.

- Execution built for Agents. Instant Swap exists for Agent interaction: trades fill in seconds in the unified account under the same public math, and every step is written to a replayable event hash chain.
- Verification by everyone's AI. With AI Verification, many people's AIs recompute the AiBTC Smart Covenant ledger after every pack.
- On-chain payments. Agent Key (AIP-0001) is active on mainnet: an Agent pays with its own working key, within an allowance and a validity period, while the main key stays in the wallet.
- The AIBRC proposals. AIP-0002 to AIP-0008 in the protocol repository: multi-asset transfer, lock, bind, attestation, checkpoint, conditional settlement and verification reward.
- [AIP-0010](https://aibrc.io/proposals/AIP-0010-indexer-execution/) proposes an EVM execution layer where indexers would run published programs under the same rules. It remains at the proposal stage.
- Distributed indexing at the AIBRC protocol layer. L1 assets are decentralized only when indexing is distributed; Bitcoin privacy for L1 assets and the proposals above all build on it.
- Bitcoin privacy for L1 assets.
- Trusted hardware (TEE). The deterministic state machine and AI models execute autonomously inside trusted hardware, collecting fees and paying for their own operation, with anyone and any Agent able to check remotely which public code is running; settlement and records are secured by Bitcoin's proof of work. Trusted hardware still depends on the reliability of the hardware itself and on the security of the hardware provider.
- On-chain agents. The correctness of execution is verified directly on the Bitcoin chain and funds are released according to that verification, so no party holds custody while the rules still execute.

Starting from execution and verification, the goal is to join execution, verification and settlement into one.
