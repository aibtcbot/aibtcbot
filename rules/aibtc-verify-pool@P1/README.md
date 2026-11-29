# aibtc-verify-pool@P1

The funding schedule for the reward pool of `aibtc-verify@V1`: when the ecosystem address adds AIBTC to the pool, in tiers that follow the number of verifying accounts, up to 150,000,000 AIBTC. What comes after is decided by proposal and vote of AIBTC holders, funded from trading revenue produced by Swap.

It does not change `aibtc-verify@V1`. The release per pack and the split by shares stay as written there.

## Why · 为什么这么做

Verification rewards go to those who actually verify and leave a public record. The network we are building starts from verification, so the pool grows with it: more verifiers, a larger pool. Adding the whole amount at once, while few accounts verify, would hand most of it to a few addresses.

验证奖励给的是真的去验证、并留下公开记录的人。奖励池跟着验证网络一起长大：验证的人越多，池子越大。

## Files

| File | What it is |
|---|---|
| `aibtc-verify-pool@P1.txt` | The schedule itself, frozen. |
| `aibtc-verify-pool@P1.notes.zh.md` | Chinese notes: why, each clause, an example. Notes can be revised; the schedule file prevails. |
| `aibtc-verify-pool@P1.txt.ots` | Bitcoin time proof of the schedule file: block 977,995, 2026-11-28 23:03:23 UTC. |

## Fingerprint

SHA-256 of every byte of `aibtc-verify-pool@P1.txt`:

```text
5ef90b65da45cf7d9cf668cf419455ef358c138ad9ada29e6c79a919dc025628
```

Check it yourself: `sha256sum 'aibtc-verify-pool@P1.txt'`.

## Check N yourself

N in clause 02 uses the number of qualified accounts in each pack's public settlement record. The records are public at `https://aibtc.bot/api/explorer/ai-verify/rounds` (field `qualifiedAccounts`; follow `before` for earlier packs).
