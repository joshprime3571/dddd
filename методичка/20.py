class Client:
    def __init__(this, code, fullname, date, money, percent):
        this.code = code
        this.fullname = fullname
        this.date = date
        this.money = money
        this.percent = percent

    def __str__(this):
        return f"Код: {this.code}, ФИО: {this.fullname}, Дата: {this.date}, Вклад: {this.money}, Процент: {this.percent}"

class Bank:
    def __init__(this):
        this.clientBase = []

    def push_client(this, client):
        this.clientBase.append(client)

    def find_by_money(this, money):
        for client in this.clientBase:
            if client.money > money:
                print(client)

    def find_by_id(this, cod):
        for client in this.clientBase:
            if client.code == cod:
                print(client)

    def find_by_percent(this, percent):
        for client in this.clientBase:
            if client.percent > percent:
                print(client)

if __name__ == "__main__":
    bank = Bank()
    bank.push_client(Client(1, "Иванов Иван Иванович", "2025-01-10", 100000, 15))
    bank.push_client(Client(2, "Сидоров Сидор Сидорович", "2026-03-01", 200000, 12))
    bank.push_client(Client(3, "Петров Петр Петрович", "2026-02-15", 50000, 10))

    bank.find_by_money(100000)
    bank.find_by_id(2)
    bank.find_by_percent(11)