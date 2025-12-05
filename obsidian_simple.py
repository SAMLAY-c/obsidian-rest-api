#!/usr/bin/env python3
"""
最简单的Obsidian API调用
基于你的原始代码风格
"""

import subprocess
import json

# API配置
api_key = "bc0c0be19938d7aa9b522cd946a2b834d97ee8627efa4c24fb9f77fc456619a3"
url = "http://127.0.0.1:27123/vault/"

# 使用curl发送请求
curl_command = [
    'curl',
    '-s',  # 静默模式
    '-H', f'Authorization: Bearer {api_key}',
    url
]

# 执行请求
result = subprocess.run(curl_command, capture_output=True, text=True)

# 打印响应
print(result.stdout)

# 如果你想要解析成JSON对象
data = json.loads(result.stdout)
print("\n文件数量:", len(data['files']))