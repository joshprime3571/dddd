class Product:
    def __init__(this, name, shop_name, price):
        this._name = name
        this._shop_name = shop_name
        this._price = price

    @property
    def name(this): return this._name

    @property
    def shop_name(this): return this._shop_name

    @property
    def price(this): return this._price

    def __add__(this, other):
        if isinstance(other, Product):
            return this._price + other._price
        return None

    def __str__(this):
        return f"Товар: {this._name}, магазин: {this._shop_name}, цена: {this._price}."

class Warehouse:
    def __init__(this, products=None):
        this._products = products if products else []

    def __getitem__(this, index):
        return this._products[index]

    def show_all(this):
        for p in this._products:
            print(p)

    def find_by_name(this, name):
        for p in this._products:
            if p.name == name:
                return p
        return "Товар отсутствует."

    def sort_by_shop(this):
        this._products.sort(key=lambda x: x.shop_name)

    def sort_by_name(this):
        this._products.sort(key=lambda x: x.name)

    def sort_by_price(this):
        this._products.sort(key=lambda x: x.price)

if __name__ == "__main__":
    p1 = Product("Батон", "Магнит", 40)
    p2 = Product("Доширак", "Пятёрочка", 50)
    p3 = Product("Lay's", "Европа", 180)

    pWarehouse = Warehouse([p1, p2, p3])

    print("Первый товар:", pWarehouse[0])

    print("Введите название товара для поиска: ")
    search_name = input()
    print(pWarehouse.find_by_name(search_name))

    print("Спортировка по ценам:")
    pWarehouse.sort_by_price()
    pWarehouse.show_all()

    print()
    print(f"Первый и второй товар стоят вместе {p1 + p2}.")