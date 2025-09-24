from jinja2 import FileSystemLoader, Environment


source = FileSystemLoader('templates')
env = Environment(loader=source)

templ = env.get_template('my.html')

print(templ.render(title='My page', numbers=list(range(20))))