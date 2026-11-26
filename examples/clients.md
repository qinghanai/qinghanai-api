# 常见客户端配置

所有客户端只需要两样东西：

| 项 | 值 |
|---|---|
| Base URL / API Host / 代理地址 | `https://qinghanai.cn/v1` |
| API Key | 在 https://qinghanai.cn 后台创建，形如 `sk-xxxx` |

> 注意：有的客户端要求地址**带** `/v1`，有的会自己补。若配置后报 404，先试着去掉或补上 `/v1` 再试。

---

## Cherry Studio

1. 设置 → 模型服务 → 添加 → 类型选 **OpenAI**
2. API 地址填 `https://qinghanai.cn/v1`
3. API 密钥填你的 Key
4. 点「检查」，成功后会拉取模型列表
5. 在「模型」里勾选要用的模型（如 `claude-sonnet-4-5`）

## NextChat（ChatGPT-Next-Web）

1. 设置 → 自定义接口
2. 接口地址填 `https://qinghanai.cn/v1`
3. API Key 填你的 Key
4. 模型下拉里手动填写模型 ID（如 `gpt-5.6`），可自定义多个

## LobeChat

1. 设置 → 语言模型 → OpenAI
2. 开启「使用自定义 API 地址」，填 `https://qinghanai.cn/v1`
3. 填 API Key
4. 在模型列表中添加自定义模型 ID

## Chatbox

1. 设置 → 模型提供方选 **OpenAI API**
2. API Host 填 `https://qinghanai.cn/v1`
3. API Key 填你的 Key
4. 模型名手填，如 `gemini-3.7-flash`

## Cursor

1. Settings → Models → OpenAI API Key
2. 打开 **Override OpenAI Base URL**，填 `https://qinghanai.cn/v1`
3. 在「Add model」里添加自定义模型名，如 `claude-opus-4-6`
4. 注意：Cursor 的部分内置模型名可能与你后台的 ID 不一致，需手动对应

## Cline（VS Code 插件）

1. API Provider 选 **OpenAI Compatible**
2. Base URL 填 `https://qinghanai.cn/v1`
3. API Key 填你的 Key
4. Model ID 手填，如 `claude-sonnet-4-5`

## Dify

1. 设置 → 模型供应商 → **OpenAI-API-compatible**
2. API endpoint 填 `https://qinghanai.cn/v1`
3. API Key 填你的 Key
4. 模型名称手填，可加多个

## LangChain（Python）

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="claude-sonnet-4-5",
    base_url="https://qinghanai.cn/v1",
    api_key="YOUR_API_KEY",
)
print(llm.invoke("你好").content)
```

## LlamaIndex（Python）

```python
from llama_index.llms.openai_like import OpenAILike

llm = OpenAILike(
    model="gpt-5.6",
    api_base="https://qinghanai.cn/v1",
    api_key="YOUR_API_KEY",
    is_chat_model=True,
)
print(llm.complete("你好"))
```

---

## 常见报错

| 报错 | 原因 | 处理 |
|---|---|---|
| `401 Unauthorized` | Key 错误、被删除，或复制时带了空格/换行 | 重新复制 Key，确认没有首尾空白 |
| `404 Not Found` | Base URL 少写或多写 `/v1` | 试 `https://qinghanai.cn/v1` 与 `https://qinghanai.cn` 两种 |
| `404 model not found` | 模型 ID 拼错，或该模型不在你的分组白名单内 | 对照 https://qinghanai.cn/models 核对 ID |
| `402 / 403 Insufficient Balance` | 账户余额不足 | 后台充值 |
| `429 Too Many Requests` | 请求频率过高 | 降低并发，或稍后重试 |
| 流式输出卡住不出字 | 客户端未开 SSE，或中间代理开了 buffering | 关掉代理缓冲，确认 `stream: true` |
