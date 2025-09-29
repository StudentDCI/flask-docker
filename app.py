from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def index():
    return "Hello from Dockerized Flask App!"

@app.route('/about')
def about():
    return "This is a simple Flask app running inside Docker"

@app.route('/status')
def status():
    return "App is running fine!"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)