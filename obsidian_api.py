#!/usr/bin/env python3
"""
Obsidian Restful API - 正确实现
基于成功的curl响应，使用subprocess调用curl与API交互
"""

import subprocess
import json
from typing import Optional, Dict, List

class ObsidianAPI:
    """Obsidian Restful API 客户端"""

    def __init__(self, api_key: str, host: str = "127.0.0.1", http_port: int = 27123):
        """
        初始化API客户端

        Args:
            api_key: API密钥
            host: Obsidian服务器地址
            http_port: HTTP端口（通常是27123）
        """
        self.api_key = api_key
        self.base_url = f"http://{host}:{http_port}"

    def _make_request(self, endpoint: str) -> Optional[Dict]:
        """
        发送API请求

        Args:
            endpoint: API端点

        Returns:
            响应数据字典，失败时返回None
        """
        url = f"{self.base_url}{endpoint}"

        curl_command = [
            'curl',
            '-s',  # 静默模式
            '-H', f'Authorization: Bearer {self.api_key}',
            '-H', 'Accept: application/json',
            url
        ]

        try:
            result = subprocess.run(
                curl_command,
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode == 0:
                return json.loads(result.stdout)
            else:
                print(f"API请求失败: {result.stderr}")
                return None

        except subprocess.TimeoutExpired:
            print("请求超时")
            return None
        except json.JSONDecodeError as e:
            print(f"解析JSON失败: {e}")
            return None
        except Exception as e:
            print(f"请求错误: {e}")
            return None

    def get_vault_files(self, path: str = "/") -> Optional[List[str]]:
        """
        获取vault中的文件列表

        Args:
            path: 目录路径，默认为根目录

        Returns:
            文件列表，失败时返回None
        """
        response = self._make_request(f"/vault/")
        if response and 'files' in response:
            return response['files']
        return None

    def list_files(self, detailed: bool = False) -> bool:
        """
        列出所有文件

        Args:
            detailed: 是否显示详细信息

        Returns:
            是否成功
        """
        files = self.get_vault_files()

        if not files:
            print("获取文件列表失败")
            return False

        print(f"✅ 找到 {len(files)} 个文件/文件夹:")
        print()

        if detailed:
            for i, file in enumerate(files, 1):
                # 检查是否是文件夹
                if file.endswith('/'):
                    print(f"{i:2d}. 📁 {file}")
                elif file.endswith('.md'):
                    print(f"{i:2d}. 📝 {file}")
                elif file.endswith(('.png', '.jpg', '.jpeg', '.gif')):
                    print(f"{i:2d}. 🖼️  {file}")
                elif file.endswith('.canvas'):
                    print(f"{i:2d}. 🎨 {file}")
                elif file.endswith('.excalidraw.md'):
                    print(f"{i:2d}. 📊 {file}")
                else:
                    print(f"{i:2d}. 📄 {file}")
        else:
            for i, file in enumerate(files, 1):
                print(f"{i:2d}. {file}")

        return True


def main():
    """主函数示例"""
    # 你的API密钥
    api_key = "bc0c0be19938d7aa9b522cd946a2b834d97ee8627efa4c24fb9f77fc456619a3"

    # 创建API客户端
    client = ObsidianAPI(api_key)

    print("Obsidian API 文件列表")
    print("=" * 50)

    # 获取并显示文件列表
    success = client.list_files(detailed=True)

    if success:
        print("\n" + "=" * 50)
        print("✅ 成功获取文件列表！")

        # 获取Markdown文件数量
        files = client.get_vault_files()
        md_files = [f for f in files if f.endswith('.md')]
        folders = [f for f in files if f.endswith('/')]

        print(f"\n📊 统计信息:")
        print(f"   Markdown文件: {len(md_files)} 个")
        print(f"   文件夹: {len(folders)} 个")
        print(f"   其他文件: {len(files) - len(md_files) - len(folders)} 个")
    else:
        print("\n❌ 获取文件列表失败")
        print("\n请检查：")
        print("1. Obsidian是否正在运行")
        print("2. Local REST API插件是否已启用")
        print("3. HTTP服务器是否已开启（端口27123）")
        print("4. API密钥是否正确")


# 原始代码的修正版本
def simple_example():
    """简单示例，类似于你的原始代码"""
    api_key = "bc0c0be19938d7aa9b522cd946a2b834d97ee8627efa4c24fb9f77fc456619a3"
    url = "http://127.0.0.1:27123/vault/"

    # 使用subprocess调用curl
    import subprocess
    import json

    curl_command = [
        'curl',
        '-s',
        '-H', f'Authorization: Bearer {api_key}',
        url
    ]

    result = subprocess.run(curl_command, capture_output=True, text=True)

    if result.returncode == 0:
        # 解析并打印JSON响应
        data = json.loads(result.stdout)
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print("请求失败")
        print(result.stderr)


if __name__ == "__main__":
    # 运行主程序
    main()

    # 或者运行简单示例
    # simple_example()