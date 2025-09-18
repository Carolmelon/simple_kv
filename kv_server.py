#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的基于HTTP协议的KV服务器
使用Flask框架，JSON文件存储，公钥鉴权
"""

import json
import os
import uuid
from flask import Flask, request, jsonify
from flask_cors import CORS
from functools import wraps

app = Flask(__name__)
# 启用CORS支持，允许所有域名跨域访问
CORS(app, 
     origins=['*'],  # 允许所有源
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],  # 允许的HTTP方法
     allow_headers=['Content-Type', 'X-API-Key', 'Authorization'],  # 允许的请求头
     supports_credentials=True,  # 支持凭证
     max_age=3600)  # 预检请求缓存时间

# 配置
DATA_DIR = './data'
DATA_FILE = os.path.join(DATA_DIR, 'kv_data.json')
API_KEY_FILE = os.path.join(DATA_DIR, 'api_key.txt')
HOST = '0.0.0.0'
PORT = 7483


def ensure_data_dir():
    """确保数据目录存在"""
    if not os.path.exists(DATA_DIR):
        try:
            os.makedirs(DATA_DIR, exist_ok=True)
            return True
        except OSError:
            return False
    return True


def load_data():
    """加载KV数据"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_data(data):
    """保存KV数据"""
    # 确保数据目录存在
    if not ensure_data_dir():
        return False
    
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except IOError:
        return False


def load_api_key():
    """加载API密钥"""
    if os.path.exists(API_KEY_FILE):
        try:
            with open(API_KEY_FILE, 'r', encoding='utf-8') as f:
                return f.read().strip()
        except IOError:
            return None
    return None


def generate_api_key():
    """生成API密钥"""
    # 确保数据目录存在
    if not ensure_data_dir():
        print(f"无法创建数据目录 {DATA_DIR}")
        return None
    
    api_key = str(uuid.uuid4())
    try:
        with open(API_KEY_FILE, 'w', encoding='utf-8') as f:
            f.write(api_key)
        print(f"API密钥已生成并保存到 {API_KEY_FILE}: {api_key}")
        return api_key
    except IOError:
        print(f"无法写入API密钥文件 {API_KEY_FILE}")
        return None


def require_auth(f):
    """鉴权装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        # 从请求头获取API密钥
        api_key = request.headers.get('X-API-Key')
        
        if not api_key:
            return jsonify({'error': '缺少API密钥，请在请求头中添加X-API-Key'}), 401
        
        # 验证API密钥
        valid_key = load_api_key()
        if not valid_key or api_key != valid_key:
            return jsonify({'error': 'API密钥无效'}), 401
        
        return f(*args, **kwargs)
    return decorated


@app.route('/health', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({'status': 'ok', 'message': 'KV服务器运行正常'})


@app.route('/kv/<key>', methods=['GET'])
@require_auth
def get_value(key):
    """获取键值"""
    data = load_data()
    
    if key in data:
        return jsonify({
            'key': key,
            'value': data[key],
            'success': True
        })
    else:
        return jsonify({
            'error': f'键 "{key}" 不存在',
            'success': False
        }), 404


@app.route('/kv/<key>', methods=['POST', 'PUT'])
@require_auth
def set_value(key):
    """设置键值"""
    try:
        # 获取请求体中的值
        json_data = request.get_json()
        if not json_data or 'value' not in json_data:
            return jsonify({
                'error': '请求体必须包含JSON格式的value字段',
                'success': False
            }), 400
        
        value = json_data['value']
        
        # 加载现有数据
        data = load_data()
        
        # 设置键值
        data[key] = value
        
        # 保存数据
        if save_data(data):
            return jsonify({
                'key': key,
                'value': value,
                'message': '键值设置成功',
                'success': True
            })
        else:
            return jsonify({
                'error': '保存数据失败',
                'success': False
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': f'设置键值时发生错误: {str(e)}',
            'success': False
        }), 500


@app.route('/kv/<key>', methods=['DELETE'])
@require_auth
def delete_value(key):
    """删除键值"""
    data = load_data()
    
    if key in data:
        del data[key]
        if save_data(data):
            return jsonify({
                'key': key,
                'message': '键值删除成功',
                'success': True
            })
        else:
            return jsonify({
                'error': '保存数据失败',
                'success': False
            }), 500
    else:
        return jsonify({
            'error': f'键 "{key}" 不存在',
            'success': False
        }), 404


@app.route('/kv', methods=['GET'])
@require_auth
def list_all():
    """列出所有键值对"""
    data = load_data()
    return jsonify({
        'data': data,
        'count': len(data),
        'success': True
    })


@app.route('/kv', methods=['DELETE'])
@require_auth
def clear_all():
    """清空所有键值对"""
    if save_data({}):
        return jsonify({
            'message': '所有键值对已清空',
            'success': True
        })
    else:
        return jsonify({
            'error': '清空数据失败',
            'success': False
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': '端点不存在', 'success': False}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '服务器内部错误', 'success': False}), 500


def main():
    """主函数"""
    print("=" * 50)
    print("简单KV服务器启动中...")
    print("=" * 50)
    
    # 检查或生成API密钥
    api_key = load_api_key()
    if not api_key:
        print("未找到API密钥文件，正在生成新的密钥...")
        api_key = generate_api_key()
        if not api_key:
            print("无法生成API密钥，服务器启动失败")
            return
    else:
        print(f"已加载API密钥: {api_key}")
    
    print(f"数据目录: {DATA_DIR}")
    print(f"数据文件: {DATA_FILE}")
    print(f"API密钥文件: {API_KEY_FILE}")
    print(f"服务器地址: http://{HOST}:{PORT}")
    print("可用端点:")
    print("  GET  /health        - 健康检查")
    print("  GET  /kv            - 列出所有键值对")
    print("  GET  /kv/<key>      - 获取指定键的值")
    print("  POST /kv/<key>      - 设置指定键的值")
    print("  PUT  /kv/<key>      - 设置指定键的值")
    print("  DELETE /kv/<key>    - 删除指定键")
    print("  DELETE /kv          - 清空所有键值对")
    print("=" * 50)
    
    # 启动服务器
    # 如果需要HTTPS支持，取消下面的注释并配置证书路径
    # app.run(host=HOST, port=PORT, debug=True, 
    #         ssl_context=('path/to/cert.pem', 'path/to/key.pem'))
    app.run(host=HOST, port=PORT, debug=True)


if __name__ == '__main__':
    main()
