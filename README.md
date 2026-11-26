# 清涵AI · 统一 AI 模型接口

[清涵AI](https://qinghanai.cn) 是一个 AI 模型统一接入服务：把 Claude、GPT、Gemini、Grok、DeepSeek、GLM、Kimi 等多家厂商的接口，统一成一套 **OpenAI 兼容协议**。改两行代码，同一套逻辑就能切换 121 个模型。

> One OpenAI-compatible endpoint for 121 models. Change `base_url` and `api_key`, keep the rest of your code.

- 官网：https://qinghanai.cn
- 完整模型清单：[models](https://qinghanai.cn/models)（121 个 model ID，按厂商分类）
- 接入文档：https://qinghanai.cn/help
- 实时价格：https://qinghanai.cn/model-plaza

---

## 为什么用统一接口

直接用各家官方 API 需要：分别注册账号、分别适配 SDK、分别管理账单、分别处理限流。模型一多，代码里就会长出一堆 `if provider == ...`。

统一接口把这层收敛掉：

| | 各家官方 API | 统一接口 |
|---|---|---|
| 接入方式 | 每家一套 SDK / 协议 | 一套 OpenAI 兼容协议 |
| 切换模型 | 改 SDK、改鉴权、改返回解析 | 只改 `model` 参数 |
| 账单 | 多份，币种与结算周期不同 | 一份，按 token 计费 |
| 线路 | 单线，故障即中断 | 同一模型可挂多线路，异常自动切换 |

---

## 快速开始

先到 https://qinghanai.cn/register 注册并创建 API Key（新用户赠送 0.5 元试用额度）。

统一 Base URL：`https://qinghanai.cn/v1`

### Python

```bash
pip install openai
```

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://qinghanai.cn/v1",
    api_key="YOUR_API_KEY",
)

resp = client.chat.completions.create(
    model="claude-sonnet-4-5",          # 换成任意支持的模型 ID
    messages=[{"role": "user", "content": "用三句话解释什么是向量数据库"}],
)
print(resp.choices[0].message.content)
```

流式输出：

```python
stream = client.chat.completions.create(
    model="gpt-5.6",
    messages=[{"role": "user", "content": "写一个 Python 快速排序"}],
    stream=True,
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

### Node.js

```bash
npm install openai
```

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://qinghanai.cn/v1",
  apiKey: process.env.QINGHAN_API_KEY,
});

const resp = await client.chat.completions.create({
  model: "gemini-3.7-flash",
  messages: [{ role: "user", content: "你好" }],
});

console.log(resp.choices[0].message.content);
```

### cURL

```bash
curl https://qinghanai.cn/v1/chat/completions \
  -H "Authorization: Bearer $QINGHAN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-pro",
    "messages": [{"role": "user", "content": "你好"}]
  }'
```

### 环境变量（推荐）

把 Key 放进环境变量，**不要硬编码进代码或提交到仓库**：

```bash
export QINGHAN_API_KEY="sk-xxxxxxxx"
```

---

## 支持的模型

共 **121** 个模型。下表为概览，完整 model ID 见 https://qinghanai.cn/models 。

| 系列 | 数量 | 代表模型 |
|---|---|---|
| Claude | 22 | `claude-opus-4-6` `claude-sonnet-4-5` `claude-haiku-4-5` `claude-fable-5` |
| GPT | 26 | `gpt-6` `gpt-5.6` `gpt-5.4-mini` `gpt-5.3-codex-spark` `gpt-image-1.5` |
| Gemini | 12 | `gemini-3.7-flash` `gemini-3.1-pro` `gemini-3-pro-image-preview` `gemini-4-carbon` |
| Grok | 5 | `grok-4.7` `grok-4.6` `grok-build` `grok-composer-2.5-fast` |
| DeepSeek | 3 | `deepseek-v4-pro` `deepseek-v4-flash` `deepseek-v4-1-flash` |
| GLM | 4 | `glm-5.3` `glm-5.3-flash` `glm-5.2` |
| Kimi | 5 | `kimi-k3` `kimi-k3.1-pro` `kimi-k2.7-code` |
| Qwen | 1 | `qwen-3.8-max` |
| 豆包 / Seedance | 4 | `doubao-seedance-2-5-260628` `doubao-seedance-2-0-fast-260128` |
| Muse | 2 | `muse-spark-1.3` `muse-wonder-1.0` |
| Embedding | 25 | `embed-text-embedding-3-large` `embed-Qwen/Qwen3-Embedding-8B` `embed-voyage-4` |
| Rerank | 12 | `rerank-v4.0-pro` `rerank-Qwen/Qwen3-Reranker-8B` `rerank-zerank-2` |

模型清单随厂商新版本发布持续更新，最新状态以 https://qinghanai.cn/models 为准。

---

## 客户端配置

任何支持「自定义 Base URL / OpenAI 兼容」的客户端都能接入。填两处即可：

| 客户端 | Base URL | 说明 |
|---|---|---|
| Cherry Studio | `https://qinghanai.cn/v1` | 添加供应商 → 类型选 OpenAI → 填地址与 Key |
| NextChat (ChatGPT-Next-Web) | `https://qinghanai.cn/v1` | 设置 → 自定义接口 |
| LobeChat | `https://qinghanai.cn/v1` | 服务商选 OpenAI → 代理地址 |
| Chatbox | `https://qinghanai.cn/v1` | API 类型 OpenAI，API Host 填该地址 |
| Cursor | `https://qinghanai.cn/v1` | Settings → Models → OpenAI API Key + Override Base URL |
| Cline (VS Code) | `https://qinghanai.cn/v1` | API Provider 选 OpenAI Compatible |
| Dify | `https://qinghanai.cn/v1` | 模型供应商 → OpenAI-API-compatible |
| LangChain | `https://qinghanai.cn/v1` | `ChatOpenAI(base_url=..., api_key=...)` |
| LlamaIndex | `https://qinghanai.cn/v1` | `OpenAILike(api_base=..., api_key=...)` |

更多客户端图文配置见 https://qinghanai.cn/help 。

---

## 计费

- 按实际 token 用量计费，**无月费、无最低消费、余额不清零**
- 单价按模型在[模型广场](https://qinghanai.cn/model-plaza)实时公示
- 支持支付宝充值，最低 10 元
- 新用户注册赠送 0.5 元试用额度，可先跑通再决定是否充值
- 余额与消费明细在后台「用量」页可查

---

## 常见问题

**Q：这和直接用官方 API 有什么区别？**
官方 API 需要分别注册、分别适配、分别对账，且单线路故障即中断。统一接口把这些收敛成一套协议、一份账单，并为同一模型提供多线路调度，降低调用中断概率。本站不训练、不拥有任何模型，只做接口聚合与转发。

**Q：`/v1/models` 能列出全部模型吗？**
可以。发送 `GET https://qinghanai.cn/v1/models` 会返回当前可用的 model 列表。

**Q：国内网络能直接访问吗？**
接口地址 `qinghanai.cn` 可直接访问，无需额外配置。首次调用前建议先跑一次 `/v1/models` 确认鉴权通过。

**Q：可以开子 Key / 给团队成员用吗？**
可以。后台支持为同一账号创建多个 API Key，并分别设置额度与模型白名单，便于按项目或按人隔离用量。

**Q：支持 function calling、图片输入、流式输出吗？**
支持。均按对应模型的原生能力提供：`stream=true` 走 SSE、`tools` 走标准 function calling、图片走 `image_url` content 类型。具体支持情况取决于所选模型本身。

**Q：Embedding 和 Rerank 怎么调用？**
使用标准 Embedding 端点 `POST /v1/embeddings`，模型名填 `embed-` 开头的 ID；Rerank 走专用端点，详见 https://qinghanai.cn/help 。

---

## 安全提示

- **API Key 等同于密码**，不要提交到 Git 仓库、不要写进前端代码、不要发在截图里
- 建议用环境变量或密钥管理服务注入；本仓库的 `.gitignore` 已包含常见密钥文件名
- 定期在后台轮换 Key，泄露后立即删除重建
- 服务端只记录调用用量（token 数、模型、时间），不保存对话内容

---

## 关于本仓库

本仓库**只包含公开的接入示例与文档**，不含任何服务端实现、配置、密钥或供应链信息。它存在的目的是：让开发者快速跑通第一个请求。

如果你在接入过程中遇到问题，欢迎开 Issue；与账户、订单、密钥相关的问题请通过官网后台的客服入口处理。

---

## Disclaimer

清涵AI 仅提供 API 聚合接入与转发服务，不提供、不训练、不拥有任何模型。所有模型名称与商标归其权利人所有。使用本服务即表示你同意遵守所在地区法律法规及各模型厂商的服务条款。

This repository contains only public integration examples and documentation. All model names and trademarks belong to their respective owners.
