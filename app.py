from flask import Flask, render_template

name = 'Grey Li'
movies = [
    {'title': 'My Neighbor Totoro', 'year': '1988'},
    {'title': 'Dead Poets Society', 'year': '1989'},
    {'title': 'A Perfect World', 'year': '1993'},
    {'title': 'Leon', 'year': '1994'},
    {'title': 'Mahjong', 'year': '1996'},
    {'title': 'Swallowtail Butterfly', 'year': '1996'},
    {'title': 'King of Comedy', 'year': '1999'},
    {'title': 'Devils on the Doorstep', 'year': '1999'},
    {'title': 'WALL-E', 'year': '2008'},
    {'title': 'The Pork of Music', 'year': '2012'},
]

app = Flask(__name__)
@app.route('/')
def home():
    return "Hello, Intern! 这是我的第一个 Flask 程序。"
@app.route('/about')
def about():
    return "关于我：一名正在努力学习 Python 的大三学生。"
@app.route('/user/<name>')
def user(name):
    return render_template('index.html', name=name, movies=movies)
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