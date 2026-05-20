class CBus:
    def __init__(this, capacity, maxSpeed):
        this.speed = 0
        this.capacity = capacity
        this.maxSpeed = maxSpeed
        this.passengers = []
        this.hasEmptySeats = True
        this.seats = {i: None for i in range(1, capacity + 1)}

    def Mount(this, *names):
        for name in names:
            if len(this.passengers) < this.capacity:
                this.passengers.append(name)
                for seat, occupant in this.seats.items():
                    if occupant is None:
                        this.seats[seat] = name
                        break
            else:
                print(f"{name} не может войти - автобус заполнен.")
        
        this.hasEmptySeats = len(this.passengers) < this.capacity

    def Dismount(this, *names):
        for name in names:
            if name in this.passengers:
                this.passengers.remove(name)
                for seat, occupant in this.seats.items():
                    if occupant == name:
                        this.seats[seat] = None
                        break
            else:
                print(f"Пассажир {name} не найден.")
        
        this.hasEmptySeats = len(this.passengers) < this.capacity

    def SpeedUp(this, value):
        this.speed = min(this.speed + value, this.maxSpeed)

    def SpeedDown(this, value):
        this.speed = max(this.speed - value, 0)

    def __contains__(this, name):
        return name in this.passengers

    def __iadd__(this, name):
        this.Mount(name)
        return this

    def __isub__(this, name):
        this.Dismount(name)
        return this

if __name__ == "__main__":
    bus = CBus(3, 100)
    
    bus += "Сидоров"
    bus += "Кочерыжкин"
    print(f"Пассажиры бусика: {bus.passengers}")
    if "Иванов" in bus:
        print("Иванов действительно находится в автобусе!")
    bus -= "Иванов"
    print(f"Пассажиры после высадки: {bus.passengers}")
    bus.SpeedUp(50)
    print(f"Скорость автобуса: {bus.speed}")