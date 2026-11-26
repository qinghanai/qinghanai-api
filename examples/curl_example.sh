#!/usr/bin/env bash
# 清涵AI 接入示例（cURL）
#
# 用法：
#   export QINGHAN_API_KEY="sk-xxxxxxxx"
#   bash curl_example.sh

set -euo pipefail

BASE="https://qinghanai.cn/v1"
KEY="${QINGHAN_API_KEY:?请先 export QINGHAN_API_KEY=sk-xxx}"

echo "=== 1. 列出可用模型（免费，不消耗额度） ==="
curl -s "$BASE/models" -H "Authorization: Bearer $KEY" |
  python3 -c "import sys,json;d=json.load(sys.stdin);print('共',len(d['data']),'个模型');print('\n'.join(sorted(m['id'] for m in d['data'])[:10]))"

echo
echo "=== 2. 普通对话 ==="
curl -s "$BASE/chat/completions" \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "用一句话说明什么是 REST"}],
    "max_tokens": 100
  }' | python3 -c "import sys,json;d=json.load(sys.stdin);print(d['choices'][0]['message']['content']);print('用量:',d.get('usage'))"

echo
echo "=== 3. 流式输出 ==="
curl -N "$BASE/chat/completions" \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.6",
    "messages": [{"role": "user", "content": "数到五，用中文"}],
    "stream": true
  }'

echo
echo "=== 4. Embedding ==="
curl -s "$BASE/embeddings" \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "embed-text-embedding-3-small",
    "input": "hello world"
  }' | python3 -c "import sys,json;d=json.load(sys.stdin);print('维度:',len(d['data'][0]['embedding']))"
