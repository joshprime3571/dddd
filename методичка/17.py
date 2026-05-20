class Worker:
    def __init__(this, name, _WhoIs, _WorkingExperience):
        this.name = name
        this.m_szWhoIs = _WhoIs
        this.m_nWorkingExperience = _WorkingExperience

    def print_info(this):
        iYearsSpent = this.m_nWorkingExperience
        if iYearsSpent % 10 == 1 and iYearsSpent % 100 != 11:
            szDuration = "год"
        elif 2 <= iYearsSpent % 10 <= 4 and (iYearsSpent % 100 < 10 or iYearsSpent % 100 >= 20):
            szDuration = "года"
        else:
            szDuration = "лет"
            
        print(f"Имя: {this.name} Должность: {this.m_szWhoIs} Стаж: {this.m_nWorkingExperience} {szDuration}")

if __name__ == "__main__":
    worker1 = Worker("Алексей", "Программист", 17)
    worker1.print_info()
    print()
    worker2 = Worker("Анна", "Маркетолог", 2)
    worker2.print_info()
    print()
    worker3 = Worker("Дмитрий", "Аналитик", 1)
    worker3.print_info()
    print()