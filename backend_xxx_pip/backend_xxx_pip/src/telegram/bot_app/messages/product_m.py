def condition_m():
    return """
Good choice!
What condition of it do you want to have a look?    
"""


def brand_m():
    return """
Yep bro!
What brand do you want to watch?
"""


def result(prod):
    product = prod[0]
    category = prod[1]
    return f"""
title - {product.title}
brand - {product.brand}
price - {product.original_price}
category - {category.name}
condition - {product.condition}
size - {product.size}
description - {product.description}
"""
