stock = {
            'football': 4,
            'boardgame': 10,
            'leggos': 1,
            'doll': 5
}

def site(func):
    def wrapper(*args, **kwargs):
        print("Hello lil bro")
        print("Here you can order something that you want")
        print("For it you need to write it")
        print("For quit just input 'quit'")
        print("                                                                    ")
        func(*args, **kwargs)
        print("                                                                    ")
        print("Have a nice day")
    return wrapper
@site
def fillable(lst):
    state = True
    x = input("So, what do you wanna order?: ")
    while state:
        try:
            if x in lst:
                print("Yes, it is")
                f = int(input(f"How many(much) {x} do you wanna order?: "))
                if f <= lst[x]:
                    print(f"Your order is done (product: {x}, amount: {f})")
                    state = False
                else:
                    print(f"Sorry, we don't have {f} of {x}. Try to ger a little less")
            else:
                x = input(f"Sorry, we don't have {x}. Choose another one: ")
        except ValueError:
            f = int(input("Sorry"))
fillable(lst=stock)