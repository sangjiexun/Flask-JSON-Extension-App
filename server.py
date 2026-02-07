from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# 基础路由
@app.route('/')
def home():
    return "Flask JSON Extension App"

# JSON GET请求示例
@app.route('/api/data', methods=['GET'])
def get_data():
    data = {
        'name': 'Flask JSON Extension',
        'version': '1.0.0',
        'description': 'A Flask extension for handling JSON requests and responses',
        'features': ['JSON serialization', 'JSON deserialization', 'Error handling']
    }
    return jsonify(data)

# JSON POST请求示例
@app.route('/api/data', methods=['POST'])
def post_data():
    if request.is_json:
        data = request.get_json()
        # 处理接收到的JSON数据
        response = {
            'status': 'success',
            'message': 'Data received successfully',
            'data': data
        }
        return jsonify(response), 201
    else:
        return jsonify({'status': 'error', 'message': 'Request must be JSON'}), 400

# JSON PUT请求示例
@app.route('/api/data/<int:id>', methods=['PUT'])
def update_data(id):
    if request.is_json:
        data = request.get_json()
        response = {
            'status': 'success',
            'message': f'Data with ID {id} updated successfully',
            'data': data
        }
        return jsonify(response)
    else:
        return jsonify({'status': 'error', 'message': 'Request must be JSON'}), 400

# JSON DELETE请求示例
@app.route('/api/data/<int:id>', methods=['DELETE'])
def delete_data(id):
    response = {
        'status': 'success',
        'message': f'Data with ID {id} deleted successfully'
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)