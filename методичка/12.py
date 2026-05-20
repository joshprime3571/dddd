class BeeElephant:
    def __init__(this, bee_part, elephant_part):
        this.bee = bee_part
        this.elephant = elephant_part

    def fly(this):
        return this.bee >= this.elephant

    def trumpet(this):
        if this.elephant < this.bee:
            return "wzzzzz"
        else:
            return "tu-tu-doo-doo!"

    def eat(this, meal, value):
        if meal == 'nectar':
            this.bee = min(100, this.bee + value)
            this.elephant = max(0, this.elephant - value)
        elif meal == 'grass':
            this.elephant = min(100, this.elephant + value)
            this.bee = max(0, this.bee - value)

    def get_parts(this):
        return (this.bee, this.elephant)

if __name__ == "__main__":
    print("Пример 1:")
    be = BeeElephant(3, 2)
    print(be.fly())
    print(be.trumpet())
    be.eat('grass', 4)
    print(be.get_parts())

    print("")
    print("Пример 2:")
    be2 = BeeElephant(13, 87)
    print(be2.fly())
    print(be2.trumpet())
    be2.eat('nectar', 90)
    print(be2.trumpet())
    print(be2.get_parts())