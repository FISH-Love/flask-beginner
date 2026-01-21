from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
    return "Hello, Intern! 这是我的第一个 Flask 程序。"
@app.route('/about')
def about():
    return "关于我：一名正在努力学习 Python 的大三学生。"
@app.route('/user/<name>')
def user(name):
    return f"这是{name}"
@app.route('/status')
def status():
    response_body = {
        "code": 200,
        "data": {},
        "messages": "success"
    }
    return response_body
if __name__ == '__main__':
    app.run(host="127.0.0.1", port=8080, debug=True)