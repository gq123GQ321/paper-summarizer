#!/usr/bin/env python3
"""检查环境变量"""

import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("环境变量检查")
print("=" * 60)

for key, value in os.environ.items():
    if key.startswith('OPENAI') or key.startswith('openai') or 'proxy' in key.lower():
        print(f"{key}: {value if len(value) < 50 else value[:50] + '...'}")

print("=" * 60)
print()
print("当前目录的 .env 文件内容:")
print("=" * 60)

try:
    with open('.env', 'r', encoding='utf-8') as f:
        print(f.read())
except FileNotFoundError:
    print(".env 文件不存在")
