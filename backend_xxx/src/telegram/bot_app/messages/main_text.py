from src.telegram.bot_app.utils.main_utils import MessageToResponse


product_properties_text = MessageToResponse("""
title - {{ product.title }}
brand - {{ product.brand }}
price - {{ product.original_price }}
category - {{ category.name }}
condition - {{ product.condition }}
size - {{ product.size }}
description - {{ product.description }}
""")
