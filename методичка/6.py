import random

class TArray:
    def __init__(this, size=5, elements=None):
        this.size = size
        if elements:
            this.elements = list(elements)
        else:
            this.elements = [0] * size

    def copy(this, other):
        this.size = other.size
        this.elements = list(other.elements)

    def PollData(this):
        this.elements = [int(input(f"Введите значение элементу {i+1}: ")) for i in range(this.size)]

    def PrintData(this):
        print(f"Данные массива: {this.elements}")

    def FindMax(this):
        return max(this.elements)

    def FindMin(this):
        return min(this.elements)

    def SortArray(this):
        this.elements.sort()

    def GetSumOfTheElements(this):
        return sum(this.elements)

    def __add__(this, value):
        new_elements = this.elements + [value]
        return TArray(this.size + 1, new_elements)

    def __mul__(this, number):
        new_elements = [x * number for x in this.elements]
        return TArray(this.size, new_elements)

if __name__ == "__main__":
    arr = TArray(3, [1, 2, 3])
    arr.PrintData()
    
    arr2 = arr + 10
    arr2.PrintData()
    
    arr3 = arr2 * 2
    arr3.PrintData()
    
    print(f"Максимум: {arr3.FindMax()}")
    print(f"Сумма: {arr3.GetSumOfTheElements()}")
    
    arr3.SortArray()
    arr3.PrintData()