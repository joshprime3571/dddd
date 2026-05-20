class Robot:
    def __init__(this, x, y):
        this.x = max(0, min(100, x))
        this.y = max(0, min(100, y))
        this.history = [(this.x, this.y)]

    def move(this, commands):
        this.history = [(this.x, this.y)]
        for command in commands:
            if command == 'N' and this.y < 100:
                this.y += 1
            elif command == 'S' and this.y > 0:
                this.y -= 1
            elif command == 'E' and this.x < 100:
                this.x += 1
            elif command == 'W' and this.x > 0:
                this.x -= 1
            this.history.append((this.x, this.y))
        return [this.x, this.y]

    def path(this):
        return this.history

if __name__ == "__main__":
    robot = Robot(50, 50) #center
    print(f"робот находится на: {robot.path()}")
    print(f"робот переместился: {robot.move('NSNSEWEWSNWE')}")
    print(f"робот перемещался по пути: {robot.path()}")