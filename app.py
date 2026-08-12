from flask import Flask, send_file
import os

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/login.html')
def login():
    return send_file('login.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(path):
        return send_file(path)
    return f"File {path} not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)