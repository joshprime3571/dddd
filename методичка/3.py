class Tomato:
    states = ["Отсутствует", "Цветение", "Зеленый", "Красный"]

    def __init__(this, index):
        this._index = index
        this._state = Tomato.states[0]

    def grow(this):
        current_index = Tomato.states.index(this._state)
        if current_index < len(Tomato.states) - 1:
            this._state = Tomato.states[current_index + 1]

    def is_ripe(this):
        return this._state == Tomato.states[-1]

class TomatoBush:
    def __init__(this, count):
        this.tomatoes = [Tomato(i) for i in range(count)]

    def grow_all(this):
        for tomato in this.tomatoes:
            tomato.grow()

    def all_are_ripe(this):
        return all(tomato.is_ripe() for tomato in this.tomatoes)

    def give_away_all(this):
        this.tomatoes = []

class Gardener:
    def __init__(this, name, plant):
        this.name = name
        this._plant = plant

    def work(this):
        print(f"Садовник по имени {this.name} ухаживает за кустом.")
        this._plant.grow_all()

    def harvest(this):
        if this._plant.all_are_ripe():
            print("Урожай собран!")
            this._plant.give_away_all()
        else:
            print("Томаты еще не созрели!!!")

    @staticmethod
    def knowledge_base():
        print("Справка по садоводству: помидоры краснеют при поспевании.")

if __name__ == "__main__":
    Gardener.knowledge_base()
    
    bush = TomatoBush(3)
    gardener = Gardener("георгий", bush)
    
    gardener.work()
    gardener.harvest()
    
    gardener.work()
    gardener.work()
    
    gardener.harvest()