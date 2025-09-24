class Bank:
    __cards = dict()

    def __init__(self):
        Bank.__cards[self] = 0

        self.card = 0

    def increase_balance(self, money):
        self.card += money
        Bank.__cards[self] = Bank.__cards[self] + money

    @property
    def balance(self):
        return self.card

    def take_out(self, money):
        if self.card - money >= 0:
            self.card -= money
            Bank.__cards[self] = Bank.__cards[self] - money
        else:
            return 'Error'


card1 = Bank()
card2 = Bank()
card1.increase_balance(700)
print(Bank.__dict__)
card1.take_out(200)
print(card1.balance)