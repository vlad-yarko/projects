# from jinja2 import FileSystemLoader, Environment
#
#
# source = FileSystemLoader('templates')
# env = Environment(loader=source)
#
# templ = env.get_template('index.html')
#
# print(templ.render(numbers=list(range(20))))


from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html', numbers=list(range(20)), title='DRAGO')


app.run(debug=True)