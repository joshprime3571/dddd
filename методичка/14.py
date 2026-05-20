class AirCastle:
    def __init__(this, height, clouds, color):
        this.height = height
        this.clouds = clouds
        this.color = color

    def __str__(this):
        return f"The AirCastle at an altitude of {this.height} meters is {this.color} with {this.clouds} clouds"

    def change_height(this, value):
        this.height = max(0, this.height + value)

    def __add__(this, n):
        this.clouds += n
        this.height += n // 5
        return this

    def __call__(this, transparency):
        if transparency == 0:
            return 0
        return (this.height // transparency) * this.clouds

    def _get_params(this):
        return (this.clouds, this.height, this.color)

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
    pCastle1 = AirCastle(150, 10, "yellow")
    pCastle2 = AirCastle(220, 13, "white")

    print(pCastle1)
    
    pCastle1.change_height(-20)
    pCastle1 + 5
    print(f"После изменений: {pCastle1}")
    print(f"Видимость при прозрачности 2: {pCastle1(2)}")
    print(f"Замок 1 меньше замка 2: {pCastle1 < pCastle2}")
    print(f"Замок 1 равен замку 2: {pCastle1 == pCastle2}")