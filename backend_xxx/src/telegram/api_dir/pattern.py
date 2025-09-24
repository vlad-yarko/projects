from abc import ABC, abstractmethod

from src.telegram.api_dir.databases.models import MyProduct
from src.telegram.api_dir.databases.engine import main_session


class Pattern(ABC):
    def __init__(self, text, message_id, image):
        self.is_good = True
        self.text = text
        self.message_id = message_id
        self.photo = image
        self.brand = 'No brand'
        # self.price_range = 'No price range'
        self.currency = 'UAH'
        self.channel_name = "No channel name"
        self.title = "No title"
        self.size = "One size"
        self.description = "No description"
        self.original_price = "No original_price"
        self.condition = "undefined"
        self.category = "Other"
        # self.delivery_options = "No delivery options"
        self.url = "No url"
        # self.payment_methods = "No payment methods"
        self.discounted_price = "No discounted price"
        self.discounted = False
        self.seller_contact = "No seller contact"


    @abstractmethod
    def get_properties(self):
        """
        Get properties from product
        """

        pass


    async def add_product(self):
        """
        Write all properties of product to Database
        """

        async with main_session() as session:

            # category_id = await Category.get(
            #     session=session,
            #     obj_id=
            # )

            for i in './\\':
                if i in self.original_price:
                    self.original_price = self.original_price.replace(i, '')
            for i in self.original_price:
                if not i.isdigit():
                    self.original_price = self.original_price.replace(i, '')
            self.original_price = float(self.original_price)

            data = {
                'photo': self.photo,
                'brand': self.brand,
                'currency': self.currency,
                'channel_name': self.channel_name,
                'title':  self.title,
                'size': self.size,
                'description': self.description,
                'original_price': self.original_price,
                'condition': self.condition,
                'url': self.url,
                'discounted_price': self.discounted_price,
                'discounted': self.discounted,
                'seller_contact': self.seller_contact,
                'category_id': self.category
            }

            await MyProduct.create(
                session=session,
                **data
            )
