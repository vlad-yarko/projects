def create_dict(file_path):
    try:
        with open(file_path, 'r') as file:
            all_products = []
            for product in file:
                name, quantity = product.strip().split(', ')
                all_products.append((name, quantity))
            all_products_dict = dict(all_products)
    except FileNotFoundError:
        return 'File not found, create it'
    return all_products_dict


def write_dict(file_path, dct):
    with open(file_path, 'w') as f:
        for n, q in dct.items():
            prod = n + ', ' + str(q)
            print(prod, file=f)
    return "products were correctly deleted"


def add_products():
    quantity = int(input('How many products do you want to add '))
    file_path = input('Input file path')
    try:
        with open(file_path, 'r') as read_file:
            all_products = [product.rstrip().split(', ')[0] for product in read_file.readlines()]
            with open(file_path, 'a') as file:
                for i in range(quantity):
                    product = input('Input your product in format "name product, quantity"')
                    try:
                        name_of_product, qun = product.split(', ')
                    except ValueError:
                        print('Incorrect input')
                    if len(product.split(', ')) == 2:
                        if isinstance(name_of_product, str) and name_of_product not in all_products and qun.isdigit():
                            print(product, file=file)
                            all_products.append(name_of_product)
                        else:
                            print('Incorrect input or product is already exist')
                    else:
                        print('Incorrect input or product is already exist')
    except FileNotFoundError:
        print('File not found, create it')


def read_products():
    file_path = input('Input file path ')
    try:
        with open(file_path, 'r') as file:
            for prod in file:
                print(prod.strip())
    except FileNotFoundError:
        print('File not found, create it')


def create_products():
    file_path = input('Input file path')
    try:
        with open(file_path, 'x'):
            print(f'{file_path} was created')
    except FileExistsError:
        print("File is already exist")


def delete_products():
    file_path = input('Input file path ')
    quantity = int(input('How many products do you want to delete? '))
    all_products_dict = create_dict(file_path)
    for i in range(quantity):
        product = input('Input name of product to delete ')
        try:
            all_products_dict.pop(product)
        except KeyError:
            print(f'No such key as {product}')
    write_dict(file_path, all_products_dict)


def edit_products():
    quantity = int(input('How many products do you want to delete '))
    file_path = input('Input file path ')
    all_products_dict = create_dict(file_path)
    for i in range(quantity):
        try:
            prod, quan = input('Input name and quantity in format (name quantity)').split()
            all_products_dict[prod] = quan
        except (ValueError, KeyError):
            print('Incorrect input')
    write_dict(file_path, all_products_dict)


crud = {
    'add': add_products,
    'delete': delete_products,
    'create': create_products,
    "read": read_products,
    "edit": edit_products
}


def main():
    while True:
        print('\n'.join(crud.keys()))
        action = input('What do you want to do? ')
        crud[action]()


