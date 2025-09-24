import json

data = {
    'name': 'Vlad',
    'email': 'vladyarik88888@gmail.com',
    'salary': 2097342748092775,
    'age': 15
}
data1 = {
    'name1': 'Vlad',
    'email1': 'vladyarik88888@gmail.com',
    'salary1': 2097342748092775,
    'age1': 15
}

with open('data.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, indent=4)
    print('\n' + json.dumps(data1, indent=4), file=file)