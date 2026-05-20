class Talking:
    def __init__(this, name):
        this.name = name
        this.yes_count = 0
        this.no_count = 0
        this.next_is_yes = True

    def to_answer(this):
        if this.next_is_yes:
            this.yes_count += 1
            this.next_is_yes = False
            return "moore-moore"
        else:
            this.no_count += 1
            this.next_is_yes = True
            return "meow-meow"

    def number_yes(this):
        return this.yes_count

    def number_no(this):
        return this.no_count

if __name__ == "__main__":
    print("Пример 1:")
    tk = Talking('Pussy')
    print(tk.to_answer())
    print(tk.to_answer())
    print(tk.to_answer())
    print(f'{tk.name} says "yes" {tk.number_yes()} times, "no" {tk.number_no()} times')

    print("")
    print("Пример 2:")
    tk = Talking('Pussy')
    tk1 = Talking('Barsik')
    print(tk.to_answer())
    print(tk1.to_answer())
    print(tk1.to_answer())
    print(tk1.to_answer())
    print(f'{tk.name} says "yes" {tk.number_yes()} times, "no" {tk.number_no()} times')
    print(f'{tk1.name} says "yes" {tk1.number_yes()} times, "no" {tk1.number_no()} times')