import math

class CAdvTriangle:
    def __init__(this, a, b):
        this.a = a
        this.b = b
        this.c = math.sqrt(a**2 + b**2)

    def Resize(this, percent):
        this.a *= (1 + percent / 100)
        this.b *= (1 + percent / 100)
        this.c = math.sqrt(this.a**2 + this.b**2)

    def GetRadius(this):
        return this.c / 2

    def GetPerimeter(this):
        return this.a + this.b + this.c

    def GetAngles(this):
        angle_a = math.degrees(math.atan(this.a / this.b))
        angle_b = math.degrees(math.atan(this.b / this.a))
        return 90, angle_a, angle_b

if __name__ == "__main__":
    pTriangle = CAdvTriangle(3, 4)
    print(f"Периметр: {pTriangle.GetPerimeter()}")
    print(f"Радиус описанной окружности: {pTriangle.GetRadius()}")
    print(f"Углы: {pTriangle.GetAngles()}")
    
    pTriangle.Resize(10)
    print(f"Новый периметр: {pTriangle.GetPerimeter()}")