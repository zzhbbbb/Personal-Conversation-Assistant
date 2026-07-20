# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

##创建客户端对象，(DEEPSEEK_API_KEY环境变量的名字，key的值)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")
#与大模型进行交互，调用的模型、对话、是不是流式输出
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "我叫石头人"},
        {"role": "user", "content": "你叫什么名字"},
    ],
    stream=False
)

print(response.choices[0].message.content)