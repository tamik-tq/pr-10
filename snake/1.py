import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL = 20  # размер одной клетки

ds = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
cl = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
font_big = pygame.font.SysFont("Arial", 40)

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)

WALL = CELL
LEFT = WALL
RIGHT = WIDTH - WALL
TOP = WALL + 40  # сверху панель счёта
BOTTOM = HEIGHT - WALL

def random_food(snake):
    
    while True:
        x = random.randrange(LEFT, RIGHT, CELL)
        y = random.randrange(TOP, BOTTOM, CELL)
        if (x, y) not in snake:
            return x, y

def draw_wall():
    
    pygame.draw.rect(ds, GRAY, (0, 40, WIDTH, WALL))           
    pygame.draw.rect(ds, GRAY, (0, HEIGHT - WALL, WIDTH, WALL)) 
    pygame.draw.rect(ds, GRAY, (0, 40, WALL, HEIGHT))        
    pygame.draw.rect(ds, GRAY, (WIDTH - WALL, 40, WALL, HEIGHT)) 

def draw_snake(snake):
    for i, (x, y) in enumerate(snake):
        color = GREEN if i == 0 else DARK_GREEN
        pygame.draw.rect(ds, color, (x, y, CELL, CELL))
        pygame.draw.rect(ds, BLACK, (x, y, CELL, CELL), 1)

def draw_food(fx, fy):
    pygame.draw.circle(ds, RED, (fx + CELL // 2, fy + CELL // 2), CELL // 2)

def draw_ui(score, level):
    pygame.draw.rect(ds, BLACK, (0, 0, WIDTH, 40))
    text_sc = font.render("Счёт: " + str(score), True, WHITE)
    text_lv = font.render("Уровень: " + str(level), True, WHITE)
    ds.blit(text_sc, (10, 8))
    ds.blit(text_lv, (450, 8))

def game_over_screen(score, level):
    ds.fill(BLACK)
    t1 = font_big.render("Игра окончена!", True, RED)
    t2 = font.render("Счёт: " + str(score) + "   Уровень: " + str(level), True, WHITE)
    t3 = font.render("Нажми любую клавишу...", True, GRAY)
    ds.blit(t1, (WIDTH // 2 - t1.get_width() // 2, 220))
    ds.blit(t2, (WIDTH // 2 - t2.get_width() // 2, 290))
    ds.blit(t3, (WIDTH // 2 - t3.get_width() // 2, 340))
    pygame.display.flip()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                return True
    return False

snake = [(200, 300), (180, 300), (160, 300)]  # змея (голова первая)
direction = (CELL, 0)  # движение вправо
fx, fy = random_food(snake)  # позиция еды

score = 0
level = 1
speed = 8          
food_count = 0    

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)
            if event.key == pygame.K_DOWN and direction != (0, -CELL):
                direction = (0, CELL)
            if event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL, 0)
            if event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

    head_x = snake[0][0] + direction[0]
    head_y = snake[0][1] + direction[1]
    new_head = (head_x, head_y)

    if head_x < LEFT or head_x >= RIGHT or head_y < TOP or head_y >= BOTTOM:
        if not game_over_screen(score, level):
            break
        # Рестарт
        snake = [(200, 300), (180, 300), (160, 300)]
        direction = (CELL, 0)
        fx, fy = random_food(snake)
        score = 0
        level = 1
        speed = 8
        food_count = 0
        continue

    if new_head in snake:
        if not game_over_screen(score, level):
            break
        snake = [(200, 300), (180, 300), (160, 300)]
        direction = (CELL, 0)
        fx, fy = random_food(snake)
        score = 0
        level = 1
        speed = 8
        food_count = 0
        continue

    snake.insert(0, new_head)

    if new_head == (fx, fy):
        score += 10
        food_count += 1

        if food_count % 3 == 0:
            level += 1
            speed += 2  

        fx, fy = random_food(snake)
    else:
        snake.pop()  

    ds.fill((20, 20, 20))
    draw_wall()
    draw_snake(snake)
    draw_food(fx, fy)
    draw_ui(score, level)

    pygame.display.flip()
    cl.tick(speed)

pygame.quit()