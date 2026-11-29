# 空投地址查询

<span translate="no">AiBTC</span> 生态创世激励：比特币社区空投

登记条件

- 该地址持有 <span translate="no">ORDI</span>, <span translate="no">SATS</span>, <span translate="no">RATS</span> 或 <span translate="no">DOG•GO•TO•THE•MOON</span>，或持有以下系列的 NFT：<span translate="no">Bitcoin Frogs</span>, <span translate="no">Bitcoin Puppets</span>, <span translate="no">NodeMonkes</span> 或 <span translate="no">Taproot Wizards</span>
- 2026 年 11 月 25 日至 2027 年 1 月 25 日（UTC），用该地址登录 aibtc.bot

无需填表，无需私信。登录即登记。

<span translate="no">AIBRC</span> 协议支持两种地址：<span translate="no">Taproot</span>（bc1p…）和单公钥 <span translate="no">Native SegWit</span>（bc1q…）。以 1 或 3 开头的地址无法获得空投。

<span translate="no">Xverse</span> 和 <span translate="no">Phantom</span> 使用支付地址登录。如果你的代币或 NFT 在 <span translate="no">Ordinals</span> 地址（bc1p…）上，请使用能以该地址登录的钱包，例如 <span translate="no">UniSat</span> 或 <span translate="no">OKX Wallet</span>。

## 1.5 亿 AIBTC 空投奖励

三项活动均使用同一个名单地址。一个地址命中多份名单，仍按一个地址计奖。

| 完成什么 | 每次奖励 | 每地址最多计入 | 最高奖励 |
| --- | ---: | ---: | ---: |
| 登录登记 | 1,000 AIBTC | ×1 | 1,000 AIBTC |
| 成功发射代币 | 1,000 AIBTC | ×1 | 1,000 AIBTC |
| Block Swap 买入 | 1,000 AIBTC | ×20 | 20,000 AIBTC |
| **每地址合计** | | | **22,000 AIBTC** |

每笔 Block Swap 买入至少 **0.0001 BTC**，在比特币链上确认后计入。每笔交易只计一次。

**先到先得。** 奖励按合格动作完成的顺序发放，1.5 亿 AIBTC 发完即止。

## 查询你的地址

<form id="airdrop-lookup">
  <input id="airdrop-address" type="text" placeholder="输入比特币地址" aria-label="输入比特币地址" aria-describedby="airdrop-result" maxlength="100" autocomplete="off" autocapitalize="none" spellcheck="false">
  <button type="submit" class="md-button">查询</button>
</form>
<div id="airdrop-result" role="status" aria-live="polite" aria-atomic="true"></div>

<div hidden>
<template id="airdrop-invalid"><p>请输入比特币主网地址。</p></template>
<template id="airdrop-loading"><p>查询中…</p></template>
<template id="airdrop-unsupported"><p>此地址类型暂不支持。<span translate="no">AIBRC</span> 协议支持 <span translate="no">Taproot</span>（bc1p…）和单公钥 <span translate="no">Native SegWit</span>（bc1q…）地址。以 1 或 3 开头的地址无法获得空投。</p></template>
<template id="airdrop-not-found"><p>此地址不在名单内。请输入持有代币或 NFT 的地址。有些钱包会为同一账户显示两个地址。</p></template>
<template id="airdrop-load-error"><p>名单加载失败，请重试。</p></template>
<template id="airdrop-found">
  <strong>符合条件</strong>
  <p data-token="ordi">此地址在 <span translate="no">ORDI</span> 持有者名单内。</p>
  <p data-token="sats">此地址在 <span translate="no">SATS</span> 持有者名单内。</p>
  <p data-token="rats">此地址在 <span translate="no">RATS</span> 持有者名单内。</p>
  <p data-token="dog">此地址在 <span translate="no">DOG•GO•TO•THE•MOON</span> 持有者名单内。</p>
  <p data-token="bitcoin-frogs">此地址在 <span translate="no">Bitcoin Frogs</span> 持有者名单内。</p>
  <p data-token="bitcoin-puppets">此地址在 <span translate="no">Bitcoin Puppets</span> 持有者名单内。</p>
  <p data-token="nodemonkes">此地址在 <span translate="no">NodeMonkes</span> 持有者名单内。</p>
  <p data-token="taproot-wizards">此地址在 <span translate="no">Taproot Wizards</span> 持有者名单内。</p>
  <p>2026 年 11 月 25 日至 2027 年 1 月 25 日（UTC），用此地址登录 aibtc.bot 即可登记。</p>
</template>
</div>

## 名单说明

名单仅包含 <span translate="no">AIBRC</span> 协议支持的 <span translate="no">Taproot</span>（bc1p）和单公钥 <span translate="no">Native SegWit</span>（bc1q）地址。以 1 或 3 开头的地址无法获得空投。 [<span translate="no">AIBRC</span> 账户模型](https://github.com/aibrc-code/aibrc/blob/main/docs/02-protocol-model.md)

- <span translate="no">ORDI</span>：比特币区块 977366 时的 17,487 个持有地址。
- <span translate="no">SATS</span>：比特币区块 977985–977987 时的 35,832 个持有地址。
- <span translate="no">RATS</span>：比特币区块 977987 时的 13,650 个持有地址。
- <span translate="no">DOG•GO•TO•THE•MOON</span>：比特币区块 977366–977370 时的 80,538 个持有地址。
- <span translate="no">Bitcoin Frogs</span>：比特币区块 977987 时的 5,010 个持有地址。
- <span translate="no">Bitcoin Puppets</span>：比特币区块 977987–977992 时的 5,875 个持有地址。
- <span translate="no">NodeMonkes</span>：比特币区块 977987 时的 4,420 个持有地址。
- <span translate="no">Taproot Wizards</span>：比特币区块 977987 时的 1,238 个持有地址。
- 名单和 SHA-256 校验值已在仓库公开，任何人或 Agent 都可以核对。
- 查询在你的浏览器内进行。
