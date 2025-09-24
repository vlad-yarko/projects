from src.telegram.bot_app.databases.models import MyProduct


def start(username):
    return f"""
Hello my dear {username}
You are in out shop - Backend XXX
If you wasn't here before you can use /help for useful using of our app
"""


def help_m():
    return """
/start - to see introduction to our app
/help - to use help for using app
/products - to start search products with filters
/search - just search product with necessary title
"""


def products():
    return """
Yep bro, what category of product do you want?    
"""


def help_products():
    return """
Help products    
"""


def search_m():
    return """
Okay bro, input your title
"""


def admin_panel_m(username):
    return f"""
Hello fucking asshole {username}
What would you like to do    
"""
