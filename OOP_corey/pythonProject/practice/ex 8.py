class Cart:
    def __init__(self):
        self.__cart = dict()

    def add_product(self, product, price, quantity=1):
        if product not in self.__cart:
            self.__cart[product] = str(price * quantity) + '_' + str(price) + '_' + str(quantity)
        else:
            total, pr, quan = map(int, self.__cart.get(product).split('_'))
            total += pr * quantity
            quan += quantity
            self.__cart[product] = str(total) + '_' + str(pr) + '_' + str(quan)

    def remove_product(self, product, quantity=1):
        if product in self.__cart:
            total, pr, quan = map(int, self.__cart.get(product).split('_'))
            if quantity == quan:
                self.__cart.pop(product)
            else:
                quan -= quantity
                total -= quan * pr
                self.__cart[product] = str(total) + '_' + str(pr) + '_' + str(quan)

    @property
    def shopping_cart(self):
        return self.__cart


cart1 = Cart()
cart1.add_product('milk', 35, 3)
cart1.add_product('chocolate', 50)
print(cart1.shopping_cart)
cart1.add_product('milk', 35)
print(cart1.shopping_cart)
cart1.remove_product('milk', 2)
cart1.remove_product('chocolate')
print(cart1.shopping_cart)