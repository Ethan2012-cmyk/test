from openai import OpenAI

# Google Gemini API 通过 OpenAI 兼容接口调用
# 文档: https://ai.google.dev/gemini-api/docs/openai
client = OpenAI(
    api_key="YOUR_GOOGLE_API_KEY",    
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
resp = client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=[{"role": "user", "content": "hi"}]
)
print(resp.choices[0].message.content)
