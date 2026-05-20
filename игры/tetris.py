import pygame
import random

pygame.init()

WIDTH = 500
HEIGHT = 700
BLOCK = 30

PLAY_WIDTH = 300
PLAY_HEIGHT = 600

TOP_LEFT_X = (WIDTH - PLAY_WIDTH) // 2
TOP_LEFT_Y = HEIGHT - PLAY_HEIGHT - 50

S = [
    ['.....',
     '.....',
     '..00.',
     '.00..',
     '.....'],

    ['.....',
     '..0..',
     '..00.',
     '...0.',
     '.....']
]

Z = [
    ['.....',
     '.....',
     '.00..',
     '..00.',
     '.....'],

    ['.....',
     '..0..',
     '.00..',
     '.0...',
     '.....']
]

I = [
    ['..0..',
     '..0..',
     '..0..',
     '..0..',
     '.....'],

    ['.....',
     '0000.',
     '.....',
     '.....',
     '.....']
]

O = [
    ['.....',
     '.....',
     '.00..',
     '.00..',
     '.....']
]

J = [
    ['.....',
     '.0...',
     '.000.',
     '.....',
     '.....'],

    ['.....',
     '..00.',
     '..0..',
     '..0..',
     '.....'],

    ['.....',
     '.....',
     '.000.',
     '...0.',
     '.....'],

    ['.....',
     '..0..',
     '..0..',
     '.00..',
     '.....']
]

L = [
    ['.....',
     '...0.',
     '.000.',
     '.....',
     '.....'],

    ['.....',
     '..0..',
     '..0..',
     '..00.',
     '.....'],

    ['.....',
     '.....',
     '.000.',
     '.0...',
     '.....'],

    ['.....',
     '.00..',
     '..0..',
     '..0..',
     '.....']
]

T = [
    ['.....',
     '..0..',
     '.000.',
     '.....',
     '.....'],

    ['.....',
     '..0..',
     '..00.',
     '..0..',
     '.....'],

    ['.....',
     '.....',
     '.000.',
     '..0..',
     '.....'],

    ['.....',
     '..0..',
     '.00..',
     '..0..',
     '.....']
]

shapes = [S, Z, I, O, J, L, T]
shape_colors = [
    (0, 255, 0),
    (255, 0, 0),
    (0, 255, 255),
    (255, 255, 0),
    (255, 165, 0),
    (0, 0, 255),
    (128, 0, 128)
]

class Piece:
    def __init__(self, x, y, shape):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = shape_colors[shapes.index(shape)]
        self.rotation = 0

def create_grid(locked_positions={}):
    grid = [[(0, 0, 0) for _ in range(10)] for _ in range(20)]

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if (x, y) in locked_positions:
                grid[y][x] = locked_positions[(x, y)]

    return grid

def convert_shape_format(shape):
    positions = []
    format_shape = shape.shape[shape.rotation % len(shape.shape)]

    for i, line in enumerate(format_shape):
        row = list(line)

        for j, column in enumerate(row):
            if column == '0':
                positions.append((shape.x + j, shape.y + i))

    positions = [(x - 2, y - 4) for x, y in positions]

    return positions

def valid_space(shape, grid):
    accepted_positions = [
        (x, y)
        for y in range(20)
        for x in range(10)
        if grid[y][x] == (0, 0, 0)
    ]

    formatted = convert_shape_format(shape)

    for pos in formatted:
        if pos not in accepted_positions:
            if pos[1] > -1:
                return False

    return True

def check_lost(positions):
    for pos in positions:
        x, y = pos
        if y < 1:
            return True

    return False

def get_shape():
    return Piece(5, 0, random.choice(shapes))

def draw_text_middle(surface, text, size, color):
    font = pygame.font.SysFont("arial", size, bold=True)
    label = font.render(text, True, color)

    surface.blit(
        label,
        (
            TOP_LEFT_X + PLAY_WIDTH / 2 - label.get_width() / 2,
            TOP_LEFT_Y + PLAY_HEIGHT / 2 - label.get_height() / 2
        )
    )

def draw_grid(surface, grid):
    sx = TOP_LEFT_X
    sy = TOP_LEFT_Y

    for i in range(len(grid)):
        pygame.draw.line(
            surface,
            (128, 128, 128),
            (sx, sy + i * BLOCK),
            (sx + PLAY_WIDTH, sy + i * BLOCK)
        )

        for j in range(len(grid[i])):
            pygame.draw.line(
                surface,
                (128, 128, 128),
                (sx + j * BLOCK, sy),
                (sx + j * BLOCK, sy + PLAY_HEIGHT)
            )

def clear_rows(grid, locked):
    inc = 0

    for i in range(len(grid)-1, -1, -1):
        row = grid[i]

        if (0, 0, 0) not in row:
            inc += 1
            ind = i

            for j in range(len(row)):
                try:
                    del locked[(j, i)]
                except:
                    pass

    if inc > 0:
        for key in sorted(list(locked), key=lambda x: x[1])[::-1]:
            x, y = key

            if y < ind:
                newKey = (x, y + inc)
                locked[newKey] = locked.pop(key)

    return inc

def draw_window(surface, grid, score=0):
    surface.fill((0, 0, 0))

    font = pygame.font.SysFont('arial', 40)
    label = font.render('TETRIS', True, (255, 255, 255))

    surface.blit(label, (WIDTH / 2 - label.get_width() / 2, 20))

    score_label = pygame.font.SysFont("arial", 25).render(
        f"Счёт: {score}",
        True,
        (255, 255, 255)
    )

    surface.blit(score_label, (30, 100))

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            pygame.draw.rect(
                surface,
                grid[y][x],
                (
                    TOP_LEFT_X + x * BLOCK,
                    TOP_LEFT_Y + y * BLOCK,
                    BLOCK,
                    BLOCK
                ),
                0
            )

    draw_grid(surface, grid)

    pygame.draw.rect(
        surface,
        (255, 0, 0),
        (TOP_LEFT_X, TOP_LEFT_Y, PLAY_WIDTH, PLAY_HEIGHT),
        5
    )

def main():
    locked_positions = {}
    grid = create_grid(locked_positions)

    change_piece = False
    run = True

    current_piece = get_shape()
    next_piece = get_shape()

    clock = pygame.time.Clock()

    fall_time = 0
    fall_speed = 0.5

    score = 0

    while run:
        grid = create_grid(locked_positions)

        fall_time += clock.get_rawtime()
        clock.tick()

        if fall_time / 1000 >= fall_speed:
            fall_time = 0
            current_piece.y += 1

            if not valid_space(current_piece, grid):
                current_piece.y -= 1
                change_piece = True

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    current_piece.x -= 1

                    if not valid_space(current_piece, grid):
                        current_piece.x += 1

                elif event.key == pygame.K_RIGHT:
                    current_piece.x += 1

                    if not valid_space(current_piece, grid):
                        current_piece.x -= 1

                elif event.key == pygame.K_DOWN:
                    current_piece.y += 1

                    if not valid_space(current_piece, grid):
                        current_piece.y -= 1

                elif event.key == pygame.K_UP:
                    current_piece.rotation += 1

                    if not valid_space(current_piece, grid):
                        current_piece.rotation -= 1

        shape_pos = convert_shape_format(current_piece)

        for x, y in shape_pos:
            if y > -1:
                grid[y][x] = current_piece.color

        if change_piece:
            for pos in shape_pos:
                locked_positions[(pos[0], pos[1])] = current_piece.color

            current_piece = next_piece
            next_piece = get_shape()

            score += clear_rows(grid, locked_positions) * 10

            change_piece = False

        draw_window(screen, grid, score)

        pygame.display.update()

        if check_lost(locked_positions):
            draw_text_middle(screen, "ИГРА ОКОНЧЕНА", 40, (255, 255, 255))
            pygame.display.update()
            pygame.time.delay(3000)
            run = False

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Тетрис")

main()

pygame.quit()