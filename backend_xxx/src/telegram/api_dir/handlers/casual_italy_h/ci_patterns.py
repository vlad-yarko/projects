from re import IGNORECASE, search

from src.telegram.api_dir.pattern import Pattern
from src.telegram.api_dir.categories import find_brand_and_category

# title_ = r"..?([\w ,()-\\|][^\n]+)\s\s?(?:❌?\w{0,7}❌?)?\s\s?"
#
# size_ = r"[\w ,()-\\|]+: ?([\w ,()-\\]*)\n\n?"
#
# add_size = r"([\w ,()-\\|][^\n]*)\n\n?"
#
# price_ = r"[\w ,()-\\|][^:]+..([\d ,\.\()-]+)"

delivery_ = r"(📦🇺🇦Доставка в Україну БЕЗКОШТОВНА \(5-7 робочих днів\)\n?📦🇪🇺Доставка по Європі 1-5 днів)"
pay_ = r"💶? ?Варіанти оплати:\s?\s?([\w ,\\|][^\n]*)"

# pattern1 = compile(r"\n?" + title_ + add_size + size_ + price_, IGNORECASE)
# pattern2 = compile(r"\n?" + title_ + size_ + price_, IGNORECASE)
# pattern3 = compile(r"\n?" + title_ + price_, IGNORECASE)

title_ = r'([\w ,()-\\|][^\n]+)'

size_ = r'розмір[\w ]*:? ?([\w\d ,()-\\|][^\n]*)'

price_ = r'ціна[\w ]*:? ?([\w\d ,()-\\|][^\n]*)'


class CasualItalyPattern(Pattern):

    # def get_properties(self):
    #
    #     find_brand_and_category(self)
    #
    #     # if delivery := search(delivery_, self.text, IGNORECASE):
    #     #     self.delivery_options = delivery.group(1)
    #     #
    #     # if pay := search(pay_, self.text, IGNORECASE):
    #     #     self.payment_methods = pay.group(1)
    #
    #     self.seller_contact = "@luxurybuyer_dasha\n@denyszinchenko"
    #     self.channel_name = "@casual_italy"
    #     self.url = f"https://t.me/casual_italy/{self.message_id}"
    #
    #     while True:
    #
    #         product = pattern1.match(self.text)
    #
    #         if product:
    #             print(1)
    #             self.title = product.group(1)
    #             self.description = product.group(2)
    #             self.size = product.group(3)
    #             self.original_price = product.group(4)
    #             break
    #
    #         product = pattern2.match(self.text)
    #         if product:
    #             print(2)
    #             self.title = product.group(1)
    #             self.size = product.group(2)
    #             self.original_price = product.group(3)
    #             break
    #
    #         product = pattern3.match(self.text)
    #         if product:
    #             print(3)
    #             self.title = product.group(1)
    #             self.original_price = product.group(2)
    #             break
    #
    #         else:
    #             print('JOJO')
    #             self.is_good = False
    #             return
    #     return

    def get_properties(self):
        find_brand_and_category(self)

        self.seller_contact = "@luxurybuyer_dasha\n@denyszinchenko"
        self.channel_name = "@casual_italy"
        self.url = f"https://t.me/casual_italy/{self.message_id}"

        title = search(title_, self.text, IGNORECASE)
        size = search(size_, self.text, IGNORECASE)
        price = search(price_, self.text, IGNORECASE)

        if title:
            self.title = title.group(1)
        if size:
            self.size = size.group(1)
        if price:
            self.original_price = price.group(1)


async def make_product(message_id, photo, text):
    if not text:
        return
    if not any(element in text for element in tuple('abcdefghijklmnopqrstuvwxyz')):
        return
    if "📦🇺🇦Доставка в Україну БЕЗКОШТОВНА (5-7 робочих днів)\n📦🇪🇺Доставка по Європі 1-5 днів".lower() in text.lower():
        prod = CasualItalyPattern(text=text, message_id=message_id, image=photo)
        prod.get_properties()
        if prod.is_good:
            await prod.add_product()
            return 'Success'
    return "Error"
