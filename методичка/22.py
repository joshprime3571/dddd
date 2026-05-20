from datetime import date

class Persona:
    def __init__(this, surname, birth_date):
        this.surname = surname
        this.birth_date = birth_date

    def get_age(this):
        today = date.today()
        return today.year - this.birth_date.year - ((today.month, today.day) < (this.birth_date.month, this.birth_date.day))

    def __str__(this):
        return f"Фамилия: {this.surname}, дата рождения: {this.birth_date}"

class Abiturient(Persona):
    def __init__(this, surname, birth_date, faculty):
        super().__init__(surname, birth_date)
        this.faculty = faculty

    def __str__(this):
        return f"Абитуриент: {this.surname}, факультет: {this.faculty}, возраст: {this.get_age()}"

class Student(Persona):
    def __init__(this, surname, birth_date, faculty, course):
        super().__init__(surname, birth_date)
        this.faculty = faculty
        this.course = course

    def __str__(this):
        return f"Студент: {this.surname}, факультет: {this.faculty}, курс: {this.course}, возраст: {this.get_age()}"

class CTeacher(Persona):
    def __init__(this, surname, birth_date, faculty, position, experience):
        super().__init__(surname, birth_date)
        this.faculty = faculty
        this.position = position
        this.experience = experience

    def __str__(this):
        return f"Преподаватель: {this.surname}, должность: {this.position}, стаж: {this.experience}, возраст: {this.get_age()}"

if __name__ == "__main__":
    people = [
        Abiturient("Петров", date(2008, 10, 27), "Информационные технологии и программирование"),
        Student("Тунцов", date(2006, 7, 12), "Информационные технологии и программирование", 3),
        CTeacher("Сидоров И.А.", date(1970, 1, 1), "Информационные технологии и программирование", "Лектор", 2),
        Abiturient("Хохлов", date(2008, 12, 30), "Экономика")
    ]

    print("==== Полная база ====")
    for p in people:
        print(p)
        
    print("=====================")

    min_age = 18
    max_age = 30
    
    print("")
    print(f"==== Поиск в диапазоне от {min_age} до {max_age} лет ====")
    for p in people:
        if min_age <= p.get_age() <= max_age:
            print(p)