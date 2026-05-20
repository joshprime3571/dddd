class Vector3D:
    def __init__(this, x, y, z):
        this.x = x
        this.y = y
        this.z = z

    def __add__(this, other):
        return Vector3D(this.x + other.x, this.y + other.y, this.z + other.z)

    def __sub__(this, other):
        return Vector3D(this.x - other.x, this.y - other.y, this.z - other.z)

    def __mul__(this, other):
        if isinstance(other, Vector3D):
            return this.x * other.x + this.y * other.y + this.z * other.z
        elif isinstance(other, (int, float)):
            return Vector3D(this.x * other, this.y * other, this.z * other)
        return None

if __name__ == "__main__":
    v1 = Vector3D(1, 2, 3)
    v2 = Vector3D(4, 5, 6)

    print(f"Сложение: {v1 + v2}")
    print(f"Вычитание: {v2 - v1}")
    print(f"Скалярное произведение (эвклидово расстояние в квадрате): {v1 * v2}")
    print(f"Умножение на 2: {v1 * 2}")