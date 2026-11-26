/**
 * 清涵AI 接入示例（Node.js 18+）
 *
 * 依赖：
 *   npm install openai
 *
 * 运行：
 *   export QINGHAN_API_KEY="sk-xxxxxxxx"
 *   node node_example.mjs
 */

import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://qinghanai.cn/v1",
  apiKey: process.env.QINGHAN_API_KEY, // 从环境变量读取，不要硬编码
});

/** 最基础的一次调用 */
async function basicChat() {
  const resp = await client.chat.completions.create({
    model: "claude-sonnet-4-5",
    messages: [{ role: "user", content: "用三句话解释什么是向量数据库" }],
  });
  console.log(resp.choices[0].message.content);
  console.log("用量：", resp.usage);
}

/** 流式输出 */
async function streamChat() {
  const stream = await client.chat.completions.create({
    model: "gpt-5.6",
    messages: [{ role: "user", content: "写一个 JS 的防抖函数，只给代码" }],
    stream: true,
  });

  for await (const chunk of stream) {
    const delta = chunk.choices?.[0]?.delta?.content;
    if (delta) process.stdout.write(delta);
  }
  process.stdout.write("\n");
}

/** 多轮对话 */
async function multiTurn() {
  const messages = [{ role: "system", content: "你是一个简洁的技术助手。" }];
  for (const q of ["什么是 SSE？", "它和 WebSocket 有什么区别？"]) {
    messages.push({ role: "user", content: q });
    const resp = await client.chat.completions.create({
      model: "gemini-3.7-flash",
      messages,
    });
    const a = resp.choices[0].message.content;
    messages.push({ role: "assistant", content: a });
    console.log("Q:", q);
    console.log("A:", a, "\n");
  }
}

/** Function calling */
async function functionCalling() {
  const resp = await client.chat.completions.create({
    model: "gpt-5.6",
    messages: [{ role: "user", content: "北京现在天气怎么样？" }],
    tools: [
      {
        type: "function",
        function: {
          name: "get_weather",
          description: "查询指定城市的天气",
          parameters: {
            type: "object",
            properties: { city: { type: "string", description: "城市名" } },
            required: ["city"],
          },
        },
      },
    ],
  });

  const call = resp.choices[0].message.tool_calls?.[0];
  if (call) {
    console.log("模型要求调用：", call.function.name, JSON.parse(call.function.arguments));
  } else {
    console.log(resp.choices[0].message.content);
  }
}

/** 列出可用模型（免费） */
async function listModels() {
  const models = await client.models.list();
  const names = models.data.map((m) => m.id).sort();
  console.log(`共 ${names.length} 个模型`);
  console.log(names.slice(0, 15).join("\n"));
}

await basicChat();
await streamChat();
// await multiTurn();
// await functionCalling();
// await listModels();
