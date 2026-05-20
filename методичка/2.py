import string

class Alphabet:
    def __init__(this, lang, letters):
        this.lang = lang
        this.letters = list(letters)

    def print(this):
        print(f"Буквы алфавита: {this.letters}")

    def letters_num(this):
        return len(this.letters)

class EngAlphabet(Alphabet):
    __letters_num = 26

    def __init__(this):
        super().__init__("En", string.ascii_uppercase)

    def is_en_letter(this, letter):
        return letter.upper() in this.letters

    def letters_num(this):
        return EngAlphabet.__letters_num

    @staticmethod
    def example():
        return "This very text has 32 characters"

if __name__ == "__main__":
    eng_alphabet = EngAlphabet()
=
    eng_alphabet.print()

    print(f"Количество букв: {eng_alphabet.letters_num()}")
    print(f"Относится ли буква F к английскому алфавиту?: {eng_alphabet.is_en_letter('F')}")
    print(f"Относится ли буква Щ к английскому алфавиту?: {eng_alphabet.is_en_letter('Щ')}")
    print(f"Пример текста: {EngAlphabet.example()}")