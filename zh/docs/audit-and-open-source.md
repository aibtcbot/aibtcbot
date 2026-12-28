# 审计与开源

任何人都能用公开的 AIBRC 编解码器、参考索引器和验算工具复核公开结果。运行验证工具不会取得应用账本的执行权或协议签名权。

让验证从页面上的结论，走向用户能够亲自检查的过程。

- 规则全文在链上：合约 0xed976e7b95d099c60318ef848c73d584ee5eb08a 的 inscriptionText() 返回全文，INSCRIPTION_TEXT_SHA256 返回全文的 SHA-256（R1 全文第 11 条）。合约没有修改规则或参数的写接口。
- 同一地址部署在以太坊、BNB Chain 和 Base。以太坊和 Base 浏览器显示源码已验证（Exact Match）：[Etherscan](https://etherscan.io/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code) · [Basescan](https://basescan.org/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code)；BNB Chain：[BscScan](https://bscscan.com/address/0xed976e7b95d099c60318ef848c73d584ee5eb08a#code)。
- [R1 审计报告](https://solidityscan.com/quickscan/0xed976e7b95d099c60318ef848c73d584ee5eb08a/etherscan/mainnet)
- 每一条公开记录写入全局默克尔树（RFC 9162），批次清单锚定比特币（OpenTimestamps）。
- AiBTC 验算方法 v2 给出计算步骤：记录指纹、默克尔包含与历史只追加、比特币锚定、成交金额与费用、流动性储备。
- 在浏览器打开任意一条记录，复制证明，交给您的 Agent 独立计算。
- 参考核验脚本：[GitHub · aibtcbot/aibtcbot/proofs](https://github.com/aibtcbot/aibtcbot/tree/main/proofs)（aibrc-merkle-reference-v3.py 及其 .sha256）。
- 核验方法与公开接口：[GitHub · aibtcbot/aibtcbot/docs/verification](https://github.com/aibtcbot/aibtcbot/tree/main/docs/verification)。
- 英文文档镜像：[GitHub · aibtcbot/aibtcbot](https://github.com/aibtcbot/aibtcbot)。
- 协议编解码开源仓库：[GitHub · aibrc-code/aibrc](https://github.com/aibrc-code/aibrc)（MIT）。
