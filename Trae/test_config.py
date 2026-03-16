#!/usr/bin/env python3
"""测试配置是否正确"""

import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("配置检查")
print("=" * 60)

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")
model = os.getenv("OPENAI_MODEL")

print(f"OPENAI_API_KEY: {'已设置' if api_key else '未设置'}")
print(f"OPENAI_BASE_URL: {base_url}")
print(f"OPENAI_MODEL: {model}")
print()

if api_key:
    print("✓ API Key 已配置")
else:
    print("✗ API Key 未配置！")

print()
print("=" * 60)
print("测试 OpenAI 客户端初始化...")
print("=" * 60)

try:
    from openai import OpenAI
    
    for key in list(os.environ.keys()):
        if key.startswith('OPENAI_') and ('PROXY' in key or 'proxy' in key):
            del os.environ[key]
    
    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        http_client=None
    )
    print("✓ OpenAI 客户端初始化成功！")
    print()
    print("发送测试请求...")
    
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "你好，请回复'测试成功'"}
        ],
        max_tokens=10
    )
    
    print(f"✓ 测试成功！响应: {response.choices[0].message.content}")
    
except Exception as e:
    print(f"✗ 错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("=" * 60)
