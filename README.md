# 简单KV服务器

这是一个基于HTTP协议的简单键值对存储服务器，使用Flask框架开发，支持基于API密钥的鉴权机制。

## 功能特性

- ✅ REST API接口
- ✅ JSON文件持久化存储
- ✅ API密钥鉴权
- ✅ 支持GET/SET/DELETE操作
- ✅ 完整的错误处理

## 安装和启动

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务器

```bash
python3 kv_server.py
```

服务器将在 `http://localhost:7483` 上运行，API密钥会自动生成并保存到 `api_key.txt` 文件中。

## API文档

### 鉴权

所有API请求都需要在请求头中包含API密钥：

```
X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b-here
```

### 可用端点

| 方法 | 端点 | 描述 |
|------|------|------|
| GET | /health | 健康检查 |
| GET | /kv | 列出所有键值对 |
| GET | /kv/{key} | 获取指定键的值 |
| POST/PUT | /kv/{key} | 设置指定键的值 |
| DELETE | /kv/{key} | 删除指定键 |
| DELETE | /kv | 清空所有键值对 |

## 使用示例

**注意：请将以下示例中的 `381adb48-b5fd-474e-b021-24bca81ccb9b` 替换为实际的API密钥（可在 `api_key.txt` 文件中查看）**

### curl 示例

#### 1. 健康检查

```bash
curl -X GET http://localhost:7483/health
```

#### 2. 设置键值对

```bash
curl -X POST http://localhost:7483/kv/username2 \
  -H "Content-Type: application/json" \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b" \
  -d '{"value": "bob"}'
```

#### 3. 获取键值

```bash
curl -X GET http://localhost:7483/kv/username \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b"
```

#### 4. 设置复杂值（JSON对象）

```bash
curl -X POST http://localhost:7483/kv/user_info \
  -H "Content-Type: application/json" \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b" \
  -d '{"value": {"name": "Alice", "age": 30, "city": "Beijing"}}'
```

#### 5. 列出所有键值对

```bash
curl -X GET http://localhost:7483/kv \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b"
```

#### 6. 删除指定键

```bash
curl -X DELETE http://localhost:7483/kv/username \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b"
```

#### 7. 清空所有数据

```bash
curl -X DELETE http://localhost:7483/kv \
  -H "X-API-Key: 381adb48-b5fd-474e-b021-24bca81ccb9b"
```

### Python 示例

```python
import requests
import json

# 配置
BASE_URL = "http://localhost:7483"
API_KEY = "381adb48-b5fd-474e-b021-24bca81ccb9b"  # 请替换为实际的API密钥

# 请求头
headers = {
    "Content-Type": "application/json",
    "X-API-Key": API_KEY
}

class KVClient:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.headers = {
            "Content-Type": "application/json",
            "X-API-Key": api_key
        }
    
    def health_check(self):
        """健康检查"""
        response = requests.get(f"{self.base_url}/health")
        return response.json()
    
    def set_value(self, key, value):
        """设置键值"""
        data = {"value": value}
        response = requests.post(
            f"{self.base_url}/kv/{key}",
            headers=self.headers,
            json=data
        )
        return response.json()
    
    def get_value(self, key):
        """获取键值"""
        response = requests.get(
            f"{self.base_url}/kv/{key}",
            headers=self.headers
        )
        return response.json()
    
    def delete_value(self, key):
        """删除键"""
        response = requests.delete(
            f"{self.base_url}/kv/{key}",
            headers=self.headers
        )
        return response.json()
    
    def list_all(self):
        """列出所有键值对"""
        response = requests.get(
            f"{self.base_url}/kv",
            headers=self.headers
        )
        return response.json()
    
    def clear_all(self):
        """清空所有数据"""
        response = requests.delete(
            f"{self.base_url}/kv",
            headers=self.headers
        )
        return response.json()

# 使用示例
if __name__ == "__main__":
    # 初始化客户端
    client = KVClient(BASE_URL, API_KEY)
    
    # 健康检查
    print("1. 健康检查:")
    print(json.dumps(client.health_check(), indent=2, ensure_ascii=False))
    print()
    
    # 设置键值
    print("2. 设置键值:")
    result = client.set_value("username", "alice")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 设置复杂对象
    print("3. 设置复杂对象:")
    user_info = {"name": "Alice", "age": 30, "city": "Beijing"}
    result = client.set_value("user_info", user_info)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 获取键值
    print("4. 获取键值:")
    result = client.get_value("username")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 获取复杂对象
    print("5. 获取复杂对象:")
    result = client.get_value("user_info")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 列出所有键值对
    print("6. 列出所有键值对:")
    result = client.list_all()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 删除单个键
    print("7. 删除键:")
    result = client.delete_value("username")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print()
    
    # 再次列出所有键值对
    print("8. 删除后列出所有键值对:")
    result = client.list_all()
    print(json.dumps(result, indent=2, ensure_ascii=False))
```

### 快速测试脚本

创建一个 `test_client.py` 文件进行快速测试：

```python
#!/usr/bin/env python3
import requests
import json

# 从文件读取API密钥
try:
    with open('api_key.txt', 'r') as f:
        API_KEY = f.read().strip()
except FileNotFoundError:
    print("错误：未找到 api_key.txt 文件，请先启动服务器")
    exit(1)

BASE_URL = "http://localhost:5000"
headers = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

# 测试设置和获取
response = requests.post(f"{BASE_URL}/kv/test", 
                        headers=headers, 
                        json={"value": "hello world"})
print("设置结果:", response.json())

response = requests.get(f"{BASE_URL}/kv/test", headers=headers)
print("获取结果:", response.json())
```

## API响应格式

### 成功响应

```json
{
    "key": "username",
    "value": "alice",
    "success": true
}
```

### 错误响应

```json
{
    "error": "键 \"nonexistent\" 不存在",
    "success": false
}
```

## 配置选项

可以在 `kv_server.py` 中修改以下配置：

- `HOST`: 服务器监听地址（默认: 0.0.0.0）
- `PORT`: 服务器端口（默认: 5000）
- `DATA_FILE`: 数据存储文件（默认: kv_data.json）
- `API_KEY_FILE`: API密钥文件（默认: api_key.txt）

## 注意事项

1. 请妥善保管 `api_key.txt` 文件中的API密钥
2. 数据存储在 `kv_data.json` 文件中，请定期备份
3. 本服务器仅用于开发和测试环境，生产环境请加强安全措施
4. 服务器支持存储任何JSON可序列化的数据类型（字符串、数字、布尔值、数组、对象等）

## 故障排除

### 常见错误

1. **401 错误 - API密钥无效**
   - 检查请求头中的 `X-API-Key` 是否正确
   - 确保使用的是 `api_key.txt` 文件中的密钥

2. **400 错误 - 请求格式错误**
   - 确保POST请求的JSON格式正确
   - 检查 `Content-Type` 头是否为 `application/json`

3. **500 错误 - 服务器内部错误**
   - 检查服务器日志
   - 确保有足够的磁盘空间写入数据文件

### 查看当前API密钥

```bash
cat api_key.txt
```
