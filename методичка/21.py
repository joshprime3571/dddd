import math

class CCar:
    def __init__(this, x=0, y=0, angle=0):
        this.x = x
        this.y = y
        this.angle = angle

    def move(this, distance):
        this.x += distance * math.cos(math.radians(this.angle))
        this.y += distance * math.sin(math.radians(this.angle))

    def turn(this, angle):
        this.angle += angle

class CBus(CCar):
    def __init__(this, x=0, y=0, angle=0):
        super().__init__(x, y, angle)
        this.passengers = 0
        this.money = 0

    def enter(this, count):
        this.passengers += count

    def leave(this, count):
        this.passengers = max(0, this.passengers - count)

    def move(this, distance):
        super().move(distance)
        this.money += this.passengers * distance

if __name__ == "__main__":
    pBus = CBus(0, 0, 0)
    pBus.enter(5)
    pBus.move(10)
    print(f"Пассажиров: {pBus.passengers}, денег: {pBus.money}")
    pBus.leave(2)
    pBus.move(5)
    print(f"Пассажиров: {pBus.passengers}, денег: {pBus.money}")