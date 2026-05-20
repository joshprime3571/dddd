class Human:
    default_name = "Василий"
    default_age = 35

    def __init__(this, name=default_name, age=default_age):
        this.name = name
        this.age = age
        this.__money = 0
        this.__house = None

    def info(this):
        print(f"Имя: {this.name}, возраст: {this.age}, деньги: {this.__money}, дом: {this.__house}")

    @staticmethod
    def default_info():
        print(f"Имя по умолчанию: {Human.default_name}, возраст по умолчанию: {Human.default_age}")

    def __make_deal(this, house, price):
        this.__money -= price
        this.__house = house

    def earn_money(this, amount):
        this.__money += amount
        print(f"Заработано {amount} денег.")
        print(f"Всего на счету: {this.__money}.")

    def buy_house(this, house, discount):
        price = house.final_price(discount)
        if this.__money >= price:
            this.__make_deal(house, price)
            print("Дом куплен успешно")
        else:
            print("Недостаточно денег для покупки!")

class House:
    def __init__(this, area_sq, price):
        this._area_sq = area_sq
        this._price = price

    def final_price(this, discount):
        return this._price - discount

class SmallHouse(House):
    def __init__(this, price):
        super().__init__(40, price)

if __name__ == "__main__":
    Human.default_info()
    person = Human("Пётр", 25)
    person.info()
    
    house = SmallHouse(20000)
    person.earn_money(25000)
    person.buy_house(house, 500)
    person.info()