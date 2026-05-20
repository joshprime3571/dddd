class Themes:
    def __init__(this, themes):
        this.themes = list(themes)

    def add_theme(this, value):
        this.themes.append(value)

    def shift_one(this):
        if this.themes:
            this.themes = [this.themes[-1]] + this.themes[:-1]

    def reverse_order(this):
        this.themes.reverse()

    def get_themes(this):
        return tuple(this.themes)

    def get_first(this):
        return this.themes[0] if this.themes else None

if __name__ == "__main__":
    print("Пример 1:")
    tl = Themes(['weather', 'rain'])
    tl.add_theme('warm')
    print(tl.get_themes())
    tl.shift_one()
    print(tl.get_first())

    print("")
    print("Пример 2:")
    tl2 = Themes(['sun', 'feeding'])
    tl2.add_theme('cool')
    tl2.shift_one()
    print(tl2.get_first())
    tl2.reverse_order()
    print(tl2.get_themes())