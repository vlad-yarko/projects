from src.telegram.bot_app.utils.main_utils import MessageToResponse


start_hand_text = MessageToResponse("""
Hello my dear {{ username }}
You are in out shop - Backend XXX
If you wasn't here before you can use /help for useful using of our app
""")


help_hand_text = MessageToResponse("""
/start - to see introduction to our app
/help - to use help for using app
/products - to start search products with filters
/search - just search product with necessary title
""")


start_filter_hand_text = MessageToResponse("""
Here you can add, remove or edit some filters
Below you can see buttons with filters, use them like before to change your filter
After you did everything use /search to go forward with new filters 
""")


advanced_help_hand_text = MessageToResponse("""
Advanced help
""")


start_search_hand_text = MessageToResponse("""
Okay bro, input your title
""")


admin_start_hand_text = MessageToResponse("""
Hello fucking asshole {{ username }}
What would you like to do   
""")
