from olx_api_wrapper import OlxApi

olx = OlxApi(country='ua')  # 'ua' for Ukraine
offers = olx.get_offers(search_term="ноутбук", region="Київ")
for offer in offers['data']:
    print(offer['title'], offer['price']['value'])
