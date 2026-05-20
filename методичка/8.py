class Snow:
    def __init__(this, count):
        this.count = count

    def __add__(this, n):
        return Snow(this.count + n)

    def __sub__(this, n):
        return Snow(max(0, this.count - n))

    def __mul__(this, n):
        return Snow(this.count * n)

    def __truediv__(this, n):
        return Snow(this.count // n)

    def MakeItSnow(this, _NumberOfSnowflakes):
        rows = this.count // _NumberOfSnowflakes
        remainder = this.count % _NumberOfSnowflakes
        
        result = ("*" * _NumberOfSnowflakes + "\n") * rows
        if remainder > 0:
            result += "*" * remainder
        return result.strip() #.trim()

if __name__ == "__main__":
    snow = Snow(25)
    snow = snow + 3
    snow = snow / 3
    snow = snow * 3
    
    print(f"Количество снежинок: {snow.count}")
    print(snow.MakeItSnow(5))