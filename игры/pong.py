import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH = 900
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PONG")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("Arial", 40)
big_font = pygame.font.SysFont("Arial", 70)

def random_color():
    return (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 15, 120)
        self.speed = 7
        self.color = WHITE

    def move_up(self):
        if self.rect.top > 0:
            self.rect.y -= self.speed

    def move_down(self):
        if self.rect.bottom < HEIGHT:
            self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT // 2, 20, 20)

        self.speed_x = random.choice([-6, 6])
        self.speed_y = random.choice([-6, 6])

        self.color = WHITE

    def move(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y *= -1
            self.change_color()

    def draw(self):
        pygame.draw.ellipse(screen, self.color, self.rect)

    def reset(self):
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.speed_x = random.choice([-6, 6])
        self.speed_y = random.choice([-6, 6])

    def change_color(self):
        self.color = random_color()

def game():
    left_paddle = Paddle(30, HEIGHT // 2 - 60)
    right_paddle = Paddle(WIDTH - 45, HEIGHT // 2 - 60)

    ball = Ball()

    score_left = 0
    score_right = 0

    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            left_paddle.move_up()

        if keys[pygame.K_s]:
            left_paddle.move_down()

        if keys[pygame.K_UP]:
            right_paddle.move_up()

        if keys[pygame.K_DOWN]:
            right_paddle.move_down()

        ball.move()

        if ball.rect.colliderect(left_paddle.rect):
            ball.speed_x *= -1
            ball.change_color()
            left_paddle.color = random_color()


        if ball.rect.colliderect(right_paddle.rect):
            ball.speed_x *= -1
            ball.change_color()
            right_paddle.color = random_color()


        if ball.rect.left <= 0:
            score_right += 1
            ball.reset()

        if ball.rect.right >= WIDTH:
            score_left += 1
            ball.reset()

        if score_left >= 5 or score_right >= 5:
            winner = "ЛЕВЫЙ ИГРОК ПОБЕДИЛ"

            if score_right >= 5:
                winner = "ПРАВЫЙ ИГРОК ПОБЕДИЛ"

            screen.fill(BLACK)

            text = big_font.render(winner, True, WHITE)

            screen.blit(
                text,
                (
                    WIDTH // 2 - text.get_width() // 2,
                    HEIGHT // 2 - text.get_height() // 2
                )
            )

            pygame.display.flip()

            pygame.time.delay(3000)

            return

        screen.fill(BLACK)

        for i in range(0, HEIGHT, 30):
            pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 5, i, 10, 20))

        score_text = font.render(
            f"{score_left} : {score_right}",
            True,
            WHITE
        )

        screen.blit(score_text, (WIDTH // 2 - 50, 20))

        left_paddle.draw()
        right_paddle.draw()
        ball.draw()

        pygame.display.flip()

def menu():
    while True:
        screen.fill(BLACK)

        title = big_font.render("PONG", True, WHITE)

        start_text = font.render("ENTER - СТАРТ", True, WHITE)
        quit_text = font.render("ESC - ВЫХОД", True, WHITE)

        controls = font.render(
            "W/S и СТРЕЛКИ ВВЕРХ/ВНИЗ",
            True,
            WHITE
        )

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))

        screen.blit(start_text, (WIDTH // 2 - 150, 260))
        screen.blit(quit_text, (WIDTH // 2 - 150, 320))
        screen.blit(controls, (WIDTH // 2 - 250, 420))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game()

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return

menu()