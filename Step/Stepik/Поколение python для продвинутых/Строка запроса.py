def build_query_string(url: dict):
    good_url = ''
    new_url = [(key, value) for key, value in url.items()]
    url = dict(sorted(new_url))
    for key, value in url.items():
        good_url += key + '=' + str(value) + '&'
    good_url = good_url.rstrip('&')
    return good_url
print(build_query_string({'name': 'timur', 'age': 28}))
