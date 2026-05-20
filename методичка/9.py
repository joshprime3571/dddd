class SnowFlake:
    def __init__(this, size):
        if size % 2 == 0:
            size += 1
        this.size = size
        this.matrix = [['-' for _ in range(size)] for _ in range(size)]
        this._update_snowflake()

    def show(this):
        for row in this.matrix:
            print(" ".join(row))
        print("-" * (this.size * 2))

    def _update_snowflake(this):
        mid = this.size // 2
        for i in range(this.size):
            for j in range(this.size):
                if i == mid or j == mid or i == j or i + j == this.size - 1:
                    this.matrix[i][j] = '*'
                else:
                    this.matrix[i][j] = '-'

    def thaw(this, steps):
        if this.size - 2 * steps > 0:
            this.size -= 2 * steps
            this.matrix = [['-' for _ in range(this.size)] for _ in range(this.size)]
            this._update_snowflake()

    def freeze(this, n):
        this.size += 2 * n
        this.matrix = [['-' for _ in range(this.size)] for _ in range(this.size)]
        this._update_snowflake()

    def thicken(this):
        new_size = this.size + 2
        new_matrix = [['-' for _ in range(new_size)] for _ in range(new_size)]
        mid = new_size // 2
        
        for i in range(new_size):
            for j in range(new_size):
                if abs(i - mid) <= 1 or abs(j - mid) <= 1 or \
                   abs(i - j) <= 1 or abs(i + j - (new_size - 1)) <= 1:
                    new_matrix[i][j] = '*'
        
        this.size = new_size
        this.matrix = new_matrix

flake = SnowFlake(10)
flake.show()

flake.thaw(1)
print("снежинки расстаяли")
flake.show()

flake.freeze(1)
print("снежинки добавлены")
flake.show()

flake.thaken = flake.thicken()
print("утолщение:")
flake.show()