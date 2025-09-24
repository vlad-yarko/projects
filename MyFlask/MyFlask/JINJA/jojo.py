from jinja2 import FileSystemLoader, Environment


source = FileSystemLoader('templates')
env = Environment(loader=source)

templ = env.get_template('index.html')

print(templ.render(title='My page', numbers=list(range(20)), for_sum=(1, 2, 3)))