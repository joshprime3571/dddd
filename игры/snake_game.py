import pygame
import pygame_menu
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
BLOCK = 20
FPS = 12
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (200, 30, 30)
BLUE = (50, 153, 213)
YELLOW = (255, 255, 102)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)
player_name = "Игрок"

last_score = 0

def draw_snake(block, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, BLACK, [x[0], x[1], block, block])

def show_score(score):
    value = score_font.render(f"Счёт: {score}", True, YELLOW)
    screen.blit(value, [10, 10])

def show_name():
    value = font_style.render(f"Игрок: {player_name}", True, WHITE)
    screen.blit(value, [10, 50])

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    screen.blit(mesg, [WIDTH / 6, HEIGHT / 3])

def set_name(value):
    global player_name
    player_name = value

def game():
    global last_score
    
    game_over = False
    game_close = False
    
    x1 = WIDTH / 2
    y1 = HEIGHT / 2
    x1_change = 0
    y1_change = 0
    snake_list = []
    snake_length = 1
    
    foodx = round(random.randrange(0, WIDTH - BLOCK) / BLOCK) * BLOCK
    foody = round(random.randrange(0, HEIGHT - BLOCK) / BLOCK) * BLOCK
    
    while not game_over:
        while game_close:
            screen.fill(BLUE)
            message("Проигрыш! C - заново | Q - выход", RED)
            final_text = score_font.render(
                f"{player_name}, ваш счёт: {last_score}",
                True,
                WHITE
            )
            screen.blit(final_text, (WIDTH // 4, HEIGHT // 2))
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -BLOCK
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = BLOCK
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -BLOCK
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = BLOCK
                    x1_change = 0
                    
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True
            
        x1 += x1_change
        y1 += y1_change
        
        screen.fill(BLUE)
        
        pygame.draw.rect(screen, GREEN, [foodx, foody, BLOCK, BLOCK])
        
        snake_head = []
        snake_head.append(x1)
        snake_head.append(y1)
        snake_list.append(snake_head)
        
        if len(snake_list) > snake_length:
            del snake_list[0]
            
        for x in snake_list[:-1]:
            if x == snake_head:
                game_close = True
                
        draw_snake(BLOCK, snake_list)
        
        last_score = snake_length - 1
        
        show_score(last_score)
        show_name()
        
        pygame.display.update()
        
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, WIDTH - BLOCK) / BLOCK) * BLOCK
            foody = round(random.randrange(0, HEIGHT - BLOCK) / BLOCK) * BLOCK
            snake_length += 1
            
        clock.tick(FPS)
        
    pygame.quit()

menu = pygame_menu.Menu(
    'Главное меню',
    WIDTH,
    HEIGHT,
    theme=pygame_menu.themes.THEME_DARK
)
menu.add.text_input('Имя игрока: ', default='Игрок', onchange=set_name)
menu.add.button('Старт', game)
menu.add.label(f'Финальный счёт: {last_score}')
menu.add.button('Выход', pygame_menu.events.EXIT)
menu.mainloop(screen)
