from flask import Flask, request, jsonify
from uuid import uuid4
from datetime import datetime
app = Flask(__name__)
users = {}
def format_user(user_id, data):
    return {
        'id': user_id,
        'name': data['name'],
        'email': data['email'],
        'created_at': data['created_at']
    }
@app.route('/')
def home():
    return jsonify({"message": "Welcome to API!"}), 200
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email required'}), 400

    user_id = str(uuid4())
    users[user_id] = {
        'name': data['name'],
        'email': data['email'],
        'created_at': datetime.now().isoformat()
    }
    return jsonify({'message': 'User created', 'user': format_user(user_id, users[user_id])}), 201
@app.route('/users', methods=['GET'])
def get_all_users():
    return jsonify([format_user(uid, udata) for uid, udata in users.items()]), 200
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(format_user(user_id, user)), 200
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    users[user_id]['name'] = data.get('name', users[user_id]['name'])
    users[user_id]['email'] = data.get('email', users[user_id]['email'])

    return jsonify({'message': 'User updated', 'user': format_user(user_id, users[user_id])}), 200
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    del users[user_id]
    return jsonify({'message': f'User {user_id} deleted'}), 200

if __name__ == '__main__':
    app.run(debug=True)