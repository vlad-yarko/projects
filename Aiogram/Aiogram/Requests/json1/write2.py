import json

data = {
    'name': 'Влад',
    'email': 'vladyarik88888@gmail.com',
    'salary': 2097342748092775,
    'age': 15
}

with open('data.json', 'w', encoding='utf-8') as file:
    print(json.dumps(data, indent=4, ensure_ascii=False), file=file)