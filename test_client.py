#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KV服务器测试客户端

==================================================
KV服务器测试客户端
服务器地址: http://devmaster.site:7483
API密钥: 922c213e-238b-4302-96ec-274f77d7a71b
==================================================

1. 健康检查...
响应: {
  "message": "KV服务器运行正常",
  "status": "ok"
}

2. 设置简单键值...
响应: {
  "key": "username",
  "message": "键值设置成功",
  "success": true,
  "value": "张三"
}

3. 设置复杂对象...
响应: {
  "key": "user_profile",
  "message": "键值设置成功",
  "success": true,
  "value": {
    "age": 25,
    "city": "上海",
    "hobbies": [
      "读书",
      "游泳",
      "编程"
    ],
    "name": "李四"
  }
}

4. 获取键值...
响应: {
  "key": "username",
  "success": true,
  "value": "张三"
}

5. 获取复杂对象...
响应: {
  "key": "user_profile",
  "success": true,
  "value": {
    "age": 25,
    "city": "上海",
    "hobbies": [
      "读书",
      "游泳",
      "编程"
    ],
    "name": "李四"
  }
}

6. 列出所有键值对...
响应: {
  "count": 2,
  "data": {
    "user_profile": {
      "age": 25,
      "city": "上海",
      "hobbies": [
        "读书",
        "游泳",
        "编程"
      ],
      "name": "李四"
    },
    "username": "张三"
  },
  "success": true
}

7. 删除键 'username'...
响应: {
  "key": "username",
  "message": "键值删除成功",
  "success": true
}

8. 删除后再次列出所有键值对...
响应: {
  "count": 1,
  "data": {
    "user_profile": {
      "age": 25,
      "city": "上海",
      "hobbies": [
        "读书",
        "游泳",
        "编程"
      ],
      "name": "李四"
    }
  },
  "success": true
}

==================================================
测试完成！
==================================================
"""

import requests
import json

def load_api_key():
    """从文件读取API密钥"""
    try:
        with open('./data/api_key.txt', 'r') as f:
            return f.read().strip()
    except FileNotFoundError:
        print("错误：未找到 api_key.txt 文件，请先启动服务器")
        return None

def main():
    # 加载API密钥
    api_key = load_api_key()
    if not api_key:
        return
    
    # BASE_URL = "http://localhost:7483"
    BASE_URL = "http://devmaster.site:7483"
    headers = {"X-API-Key": api_key, "Content-Type": "application/json"}
    
    print("=" * 50)
    print("KV服务器测试客户端")
    print(f"服务器地址: {BASE_URL}")
    print(f"API密钥: {api_key}")
    print("=" * 50)
    
    try:
        # 1. 健康检查
        print("\n1. 健康检查...")
        response = requests.get(f"{BASE_URL}/health")
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 2. 设置简单键值
        print("\n2. 设置简单键值...")
        response = requests.post(f"{BASE_URL}/kv/username", 
                               headers=headers, 
                               json={"value": "张三"})
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 3. 设置复杂对象
        print("\n3. 设置复杂对象...")
        user_data = {
            "name": "李四",
            "age": 25,
            "city": "上海",
            "hobbies": ["读书", "游泳", "编程"]
        }
        response = requests.post(f"{BASE_URL}/kv/user_profile", 
                               headers=headers, 
                               json={"value": user_data})
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 4. 获取键值
        print("\n4. 获取键值...")
        response = requests.get(f"{BASE_URL}/kv/username", headers=headers)
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 5. 获取复杂对象
        print("\n5. 获取复杂对象...")
        response = requests.get(f"{BASE_URL}/kv/user_profile", headers=headers)
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 6. 列出所有键值对
        print("\n6. 列出所有键值对...")
        response = requests.get(f"{BASE_URL}/kv", headers=headers)
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 7. 删除键
        print("\n7. 删除键 'username'...")
        response = requests.delete(f"{BASE_URL}/kv/username", headers=headers)
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        # 8. 再次列出所有键值对
        print("\n8. 删除后再次列出所有键值对...")
        response = requests.get(f"{BASE_URL}/kv", headers=headers)
        print("响应:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        
        print("\n" + "=" * 50)
        print("测试完成！")
        print("=" * 50)
        
    except requests.exceptions.ConnectionError:
        print("错误：无法连接到服务器，请确保服务器正在运行")
    except Exception as e:
        print(f"测试过程中发生错误: {e}")

if __name__ == "__main__":
    main()
