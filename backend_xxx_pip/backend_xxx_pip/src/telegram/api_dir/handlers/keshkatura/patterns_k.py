from re import IGNORECASE, search

from src.telegram.api_dir.pattern import Pattern
from src.telegram.api_dir.categories import find_brand_and_category


title_ = r"([^#][a-zA-Z -|][^\n]{5,60})"

size_ = r"(?:Розмір|size)\s?:?-? ?([-()| \d\w\\\.\/,][^\n]*)"

condition_ = r"[\w\d\\\.\ -]*(?:стан|condition) ?:?-? ?([\w\d\\\.\/ -]*[^\n])"

price_ = r"(?:Ціна|price)\s?:?-? ?([\d ,\.\/()-|][^\nгuт]*)"


class KeshkaturaPattern(Pattern):

    def get_properties(self):

        find_brand_and_category(self)

        self.channel_name = "keshkaturasklep"
        self.url = f"https://t.me/keshkaturasklep/{self.message_id}"

        if search(r'(used|використа|ідеал)', self.text, IGNORECASE):
            self.condition = 'used'
        # if search(r'()', self.text, IGNORECASE):
        #     self.condition = 'new'

        title = search(title_, self.text, IGNORECASE)
        if title:
            self.title = title.group(1).strip()
        size = search(size_, self.text, IGNORECASE)
        if size:
            self.size = size.group(1).strip()
        condition = search(condition_, self.text, IGNORECASE)
        if condition:
            condition = condition.group(1).lower().replace('стан', "")
            self.condition = condition.strip()
        price = search(price_, self.text, IGNORECASE)
        if price:
            self.original_price = price.group(1).strip()
        if 'грн' or 'uah' or 'uan' in self.text.lower():
            self.currency = 'UAH'

        print(self.title)
        print(self.description)
        print(self.size)
        print(self.condition)
        print(self.original_price)
        print('------')

        if not price:
            self.is_good = False

        return


async def make_product(message_id, photo, text):
    if not text:
        return
    if '\n' not in text:
        return
    prod = KeshkaturaPattern(text=text, message_id=message_id, image=photo)
    prod.get_properties()
    if prod.is_good:
        await prod.add_product()
        return 'Success'
    return "Error"
