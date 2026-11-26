"""清涵AI 接入示例（Python）

依赖：
    pip install openai

运行：
    export QINGHAN_API_KEY="sk-xxxxxxxx"
    python python_example.py
"""

import os

from openai import OpenAI

BASE_URL = "https://qinghanai.cn/v1"
MODEL = "claude-sonnet-4-5"     # 任意支持的 model ID，完整清单见 https://qinghanai.cn/models

client = OpenAI(
    base_url=BASE_URL,
    api_key=os.environ["QINGHAN_API_KEY"],   # 从环境变量读取，不要硬编码
)


def basic_chat():
    """最基础的一次调用。"""
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "用三句话解释什么是向量数据库"}],
    )
    print(resp.choices[0].message.content)
    print("---")
    print("用量：", resp.usage)


def stream_chat():
    """流式输出（SSE），适合聊天界面。"""
    stream = client.chat.completions.create(
        model="gpt-5.6",
        messages=[{"role": "user", "content": "写一个 Python 快速排序，只给代码"}],
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def multi_turn():
    """多轮对话：客户端自己维护 messages 历史。"""
    messages = [{"role": "system", "content": "你是一个简洁的技术助手。"}]
    for q in ["Python 的 GIL 是什么？", "那它影响多线程 IO 吗？"]:
        messages.append({"role": "user", "content": q})
        resp = client.chat.completions.create(model=MODEL, messages=messages)
        answer = resp.choices[0].message.content
        messages.append({"role": "assistant", "content": answer})
        print("Q:", q)
        print("A:", answer, "\n")


def compare_models(prompt: str, models: list[str]):
    """同一个问题横向对比多个模型，接口完全一致，只换 model 参数。"""
    for m in models:
        try:
            resp = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
            )
            text = (resp.choices[0].message.content or "").strip().replace("\n", " ")
            print(f"[{m}] {text[:120]}...")
        except Exception as e:
            print(f"[{m}] 失败：{e}")


def embedding():
    """Embedding 向量化，用于 RAG / 语义检索。"""
    resp = client.embeddings.create(
        model="embed-text-embedding-3-small",
        input=["第一款句子", "第二款句子"],
    )
    print("向量维度：", len(resp.data[0].embedding))


def list_models():
    """列出当前可用的模型 ID（免费，不消耗额度）。"""
    models = client.models.list()
    names = sorted(m.id for m in models.data)
    print(f"共 {len(names)} 个模型")
    for n in names[:15]:
        print(" -", n)


if __name__ == "__main__":
    basic_chat()
    stream_chat()
    # multi_turn()
    # compare_models("一句话说明 REST 和 GraphQL 的区别", ["claude-sonnet-4-5", "gpt-5.6", "gemini-3.7-flash"])
    # embedding()
    # list_models()
