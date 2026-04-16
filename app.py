from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h2>Welcome to Flask App</h2>"

@app.route('/my_name')
def my_name():
    return "<h2>My name is Nattabi Joanitah</h2>"

if __name__ == '__main__':
    app.run(debug=True)