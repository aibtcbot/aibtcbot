# 06 浏览器与 Agent

### 让每个人的 Agent，成为比特币生态的独立验证者

Don’t Trust. Verify. With Your Own Agent.

比特币让人们可以验证，而不必盲目信任。Agent 的到来，让这份能力有机会走出开发者的终端，进入每个人的日常。

AiBTC 的V1浏览器反设计：它不负责让你相信，它负责把证据全部交到你手里。 原始记录、批次清单、OTS 证明、区块号，全部可以复制走、离线算。你把这包东西丢给任何一个 AI，它就能独立得出结论——和 AiBTC 说的一样，或者不一样。

## 排线：一笔交易怎样变成比特币上的一个指纹 {#c6-s1}

```text
一笔成交
  │  canonical_payload（原始字节，不许重排）
  ▼
事件哈希  event_hash = SHA256(TAG‖TAG‖prev_hash‖seq‖len‖payload)
  │  每条记录都包着上一条的哈希 → 首尾相扣的哈希链
  ▼
全局默克尔树  RFC 9162：叶子为 event_hash，承诺截至第 N 笔
  │  包含证明：本笔 → treeRoot
  ▼
批次清单  manifest { logEpoch, treeSize, treeRoot, chainTip, prevCheckpoint, ... }
  │  checkpoint_digest = SHA256("AIBRC-CHECKPOINT-V1"‖manifest)
  ▼
OTS 证明  提交给 ≥2 个独立（如 alice.btc.calendar / finney.eternitywall）
  │  日历把摘要汇成默克尔树，树根写进一笔比特币交易
  ▼
比特币区块 H  默克尔根 = 独立浏览器上同一区块的默克尔根
```

四层指纹，每一层都能用公开公式重算：

| 层 | 固定了什么 | 改动会怎样 |
| --- | --- | --- |
| event_hash | 这一笔的全部字段 + 它前面那一笔 | 改任何字段，哈希变，后面所有记录全部断链 |
| treeRoot | 截至第 N 笔的有序记录 | 改动叶子、位置或历史前缀，证明不再匹配 |
| checkpoint_digest | 清单（含日志时代、树大小、根、前一批次） | 批次之间也是链，改历史批次要连改后面所有批次 |
| 比特币默克尔根 | 这个 digest 在区块 H 之前存在 | 改不了，除非重写比特币 |

## 一、查询交易：哈希搜索、记录详情 {#c6-s2}

```text
搜索入口
    ├─ 事件哈希 / 命令哈希 → 单条执行记录
    ├─ 序号 sequence      → 全局事件流定位
    ├─ 比特币 txid        → 根部署 / 充值 / 提现 / 区块 Swap
    ├─ 资产 ID            → 资产页：根交易、规则身份、供应、流动性
    └─ 账户引用           → 账户页：公开引用下的交易历史
```

记录详情页三个区域：

| 区域 | 内容 | 用途 |
| --- | --- | --- |
| 展示层 display | 方向、金额、手续费、前后阶段、各类哈希 | 人看 |
| 记录层 record | canonical_payload 原始字节、event_hash、previous_event_hash | 机器算 ① |
| 证明层 inclusion + checkpoint + ots + bitcoin | 批次清单、digest、OTS 文件、区块高度与哈希 | 机器算 ②③④ |

只有展示层验不了任何东西，哈希是对原始字节算的，重新排版就对不上。所以"复制记录"按钮复制的是三层完整包，不是展示层。

公开记录不含充提地址、txid、内部 ID，只放命令哈希、账户引用哈希与规则版本哈希。

## 二、查看上链：批次、区块、确认状态 {#c6-s3}

每条记录标明走到了哪一步：

| 状态 | 含义 | 用户该怎么看 |
| --- | --- | --- |
| 已发布 PUBLISHED | 记录已进哈希链，尚未归入批次 | AiBTC 已承诺，还没到比特币 |
| 已打包 CHECKPOINTED | 已归入某批次，OTS 待确认 | 摘要已提交日历，等区块 |
| 已锚定 ANCHORED | OTS 回到比特币区块 H | 可以独立验证了 |
| 锚定不一致 MISMATCH | 本地记录与链上对不上 | 需要关注 |

## 三、复制记录：原始数据、完整证明 {#c6-s4}

点击"复制证明"，得到一个 JSON 包（schema AIBRC_EXPLORER_PROOF_COPY_V2）：

```text
{
  material_integrity   ← 网页本地自检，不是独立结果
  record               ← canonical_payload + event_hash + previous_event_hash
  inclusion            ← 本笔的默克尔包含证明
  display              ← 人看的字段
  market_key           ← 本笔所属市场的代码，和 list_markets / get_market 用的同一个；
                         不属于市场的记录为 null
  checkpoint           ← canonical_manifest + checkpoint_digest
  ots                  ← OTS 文件 base64
  bitcoin              ← 区块高度 / 哈希 / 时间
}
```

拿走这个包，用户不需要再访问 AiBTC。AiBTC 下线、页面改版、数据库被改，都不影响已经复制走的证据。开源参考：[GitHub · aibtcbot/aibtcbot](https://github.com/aibtcbot/aibtcbot)

## 四、Agent 验证：把证明丢给 AI，三分钟得到结论 {#c6-s5}

这是整个浏览器的核心用法。用户不需要懂哈希，只需要会复制粘贴。

### 操作步骤

```text
① 在记录页点「复制证明」
② 打开任意 AI（Claude / ChatGPT / Gemini / 本地模型）
③ 粘贴「AiBTC 验算方法 v2」+ 证明包
④ 让 AI 实际计算（不是读一遍），输出每项 一致 / 不一致 / 材料未带齐
```

### AI 会做什么

```text
① 记录指纹   用 payload 原始字节重算 event_hash  → 对不对
② 包含证明   按 RFC 9162 核本笔的位置和路径 → 是否等于清单 treeRoot
③ 打包指纹   重算 checkpoint_digest  → 清单有没有被改
④ 比特币     解析 OTS → 得到高度 H 和默克尔根
             再去 mempool.space 独立查 H 号区块  → 两边默克尔根是否相同
⑤ 成交复算   按公开公式（x·y=k，整数向下取整，手续费向上取整）重算 amountOut、fee
```

对实际复制件逐项给出结果

| 核对项 | 结果 |
| --- | --- |
| 记录指纹 | 实际计算一致／不一致 |
| 包含证明 | 本笔的位置、树大小与根是否一致 |
| 清单指纹 | 实际计算是否等于 checkpoint_digest |
| OTS 与比特币 | 核摘要、见证与独立区块 |
| 历史只追加 | 有新旧已认证树头时核一致性证明 |
| 成交复算 | 固定价格成交和 AMM 成交按各自公开公式核；联合曲线阶段写“未覆盖” |

### 用户得到的结论是什么

| AI 能告诉你 | AI 不能告诉你 |
| --- | --- |
| 这笔记录在区块 H 之前已经存在，AiBTC 改不了 | 未公开的业务是否漏记 |
| 金额按公开公式算对了 | 储备金够不够（需要储备数据） |
| 本笔包含在截至第 N 笔的历史里 | 未公开业务是否漏记 |

复制件带本笔的包含证明，不需要另取整个批次的记录。

[下载参考核验脚本](https://aibtc.io/proofs/aibrc-merkle-reference-v3.py)：使用 Python 3 核记录与清单指纹、包含与一致性证明，OTS／比特币按方法独立计算。开源参考：[GitHub · aibtcbot/aibtcbot/proofs](https://github.com/aibtcbot/aibtcbot/tree/main/proofs)

## 五、Agent 交互：表达意图、交易预览、钱包授权 {#c6-s6}

验证之外，Agent 还能替用户参与交易，但路径固定，签名永远在用户手里。

```text
"帮我用 5 万聪买这个资产"
         ▼
Agent 读规则：规则版本哈希、费率、是否已毕业、当前虚拟储备
         ▼
调用确定性预览接口 → 预期成交量、手续费拆分、未成交退回
         ▼
把预览摆给用户看
         ▼
用户本地钱包签名 / 会话授权   ← Agent 不碰私钥
         ▼
CORE 幂等执行 → 事件写入哈希链
         ▼
Agent 事后复算这笔成交，确认与预览一致
```

接口按 Agent 友好设计：机器可读规范、幂等请求 ID、确定性预览、按身份限流。Agent 可以预览、比对、提醒、代填，不能决定交易有效性、不能修改余额、不能自动广播资金。

## 六、生态方向：开放接口、用户级执行与验证网络 {#c6-s7}

```text
今天 ────────────────────────────────────────────────────────────────────────────► 更远
─────────────               ─────────────                     ─────────────
浏览器 + 复制证明包         参考校验器 + MCP / CLI            用户级见证网络
任意 AI 可按方法 v2 复算    Agent 从快照重放整条链            N 个独立 Agent 签名见证
单笔验证                    全量 JSONL 导出 + 状态哈希比对    不一致自动告警 / HALT
```

见证而非共识。 用户的 Agent 跑参考校验器算出高度 H 的状态哈希，用钱包签一条"H 的状态 = X"的见证发回 AiBTC；页面显示"N 个独立 Agent 见证一致"。无领导、无质押、无惩罚。

### 浏览器给人看，Agent 给机器算，钱包给用户做主

Don’t Trust. Verify. With Your Own Agent.
