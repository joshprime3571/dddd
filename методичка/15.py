class GoodIfrit:
    def __init__(this, height, name, goodness):
        this.height = height
        this.name = name
        this.goodness = goodness

    def __str__(this):
        return f"Good Ifrit {this.name}, height {this.height}, goodness {this.goodness}"

    def change_goodness(this, value):
        this.goodness = max(0, this.goodness + value)

    def __add__(this, number):
        return GoodIfrit(this.height + number, this.name, this.goodness)

    def __call__(this, argument):
        return argument * this.goodness // this.height

    def _get_params(this):
        return (this.goodness, this.height, this.name)

    def __eq__(this, other):
        return this._get_params() == other._get_params()

    def __ne__(this, other):
        return this._get_params() != other._get_params()

    def __lt__(this, other):
        return this._get_params() < other._get_params()

    def __le__(this, other):
        return this._get_params() <= other._get_params()

    def __gt__(this, other):
        return this._get_params() > other._get_params()

    def __ge__(this, other):
        return this._get_params() >= other._get_params()

if __name__ == "__main__":
    print("Пример 1:")
    gi = GoodIfrit(80, "Hazrul", 3)
    gi.change_goodness(4)
    print(gi)
    gi1 = gi + 15
    print(gi1)
    print(gi(31))

    print("")
    print("Пример 2:")
    gi = GoodIfrit(80, "Hazrul", 3)
    gi1 = GoodIfrit(80, "Dalziel", 1)
    print(gi < gi1)
    gi1.change_goodness(2)
    print(gi > gi1)
    print(gi, gi1, sep='\n')