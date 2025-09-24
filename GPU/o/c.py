from pydantic import BaseModel, conlist


class ItemsSchema(BaseModel):
    items: conlist(str, min_length=2, max_length=5)


items1 = ItemsSchema(items=['', ''])
print(items1.items)
items2 = ItemsSchema(items=['', '', '', '', 'fa', 'fda'])
