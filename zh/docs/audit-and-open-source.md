# 审计与开源

任何人都能用公开的 AIBRC 编解码器、参考索引器和验算工具复核公开结果。运行验证工具不会取得应用账本的执行权或协议签名权。

让验证从页面上的结论，走向用户能够亲自检查的过程。

## R1 智能契约

- 规则全文在链上：合约 0xed976e7b95d099c60318ef848c73d584ee5eb08a 的 inscriptionText() 返回全文，INSCRIPTION_TEXT_SHA256 返回全文的 SHA-256（R1 全文第 11 条）。合约没有修改规则或参数的写接口。
- 同一地址部署在以太坊、BNB Chain 和 Base。以太坊和 Base 浏览器显示源码已验证（Exact Match）：[Etherscan](https://etherscan.io/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code) · [Basescan](https://basescan.org/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code)；BNB Chain：[BscScan](https://bscscan.com/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code)。
- [R1 合约自动扫描结果（SolidityScan）](https://solidityscan.com/quickscan/0xed976e7b95d099c60318ef848c73d584ee5eb08a/etherscan/mainnet)
- R1 参考向量和核对脚本：[GitHub · aibrc-code/aibrc/reference/r1](https://github.com/aibrc-code/aibrc/tree/main/reference/r1)。

## AIBRC 协议

- 公开一致性向量：操作 139 例、指令提取 15 例、链重放 8 例、交易样本 6 例。在仓库根目录运行 npm run vectors:check 即可重跑：[aibrc.io/vectors](https://aibrc.io/vectors/)。
- Agent Key（AIP-0001）：149 例，带 Python 参考实现，运行 python3 reference/agent-key/reference.py。
- 交付输出（AIP-0009）：[向量文件](https://github.com/aibrc-code/aibrc/blob/main/reference/delivery-output/vectors.json)。
- 参考索引器：从比特币区块独立重建余额，每个高度有一个状态哈希可以对比：[运行说明](https://aibrc.io/docs/run-indexer/)。
- 协议编解码开源仓库：[GitHub · aibrc-code/aibrc](https://github.com/aibrc-code/aibrc)（MIT）。

## 签名

- 哪些签名有效：授权向量 19 例，覆盖见证形状和签名类型：[authorization-vectors.json](https://github.com/aibrc-code/aibrc/blob/main/vectors/authorization-vectors.json)。
- 转账签名参考页：用 UniSat 或 OKX Wallet 在本地构建、签名并广播，不需要账户，没有后台：[aibrc.io/sign](https://aibrc.io/sign/)。
- Atom Unit：区块 Swap 里，用户和 Atom Unit 各自签自己的输入，合成一笔比特币交易：[Atom Unit 协议](https://aibtc.io/docs/atom-unit/) · [钱包签名](https://aibtc.io/docs/wallet-signatures/)。

## 成交记录

- 每一条公开记录写入全局默克尔树（RFC 9162），批次清单锚定比特币（OpenTimestamps）。
- AiBTC 验算方法 v2 给出计算步骤：记录指纹、默克尔包含与历史只追加、比特币锚定、成交金额与费用、流动性储备。
- 在浏览器打开任意一条记录，复制证明，交给您的 Agent 独立计算。
- 参考核验脚本：[GitHub · aibtcbot/aibtcbot/proofs](https://github.com/aibtcbot/aibtcbot/tree/main/proofs)（aibrc-merkle-reference-v3.py 及其 .sha256）。
- 核验方法与公开接口：[GitHub · aibtcbot/aibtcbot/docs/verification](https://github.com/aibtcbot/aibtcbot/tree/main/docs/verification)。
- 英文文档镜像：[GitHub · aibtcbot/aibtcbot](https://github.com/aibtcbot/aibtcbot)。
