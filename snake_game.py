import pygame
import time
import random

# Initialize pygame
pygame.init()

# Colors
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Display dimensions
width = 600
height = 400
display = pygame.display.set_mode((width, height))
pygame.display.set_caption('Snake Game')

# Game clock
clock = pygame.time.Clock()
snake_block = 10
snake_speed = 15

# Font styles
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def our_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(display, black, [x[0], x[1], snake_block, snake_block])

def Your_score(score):
    value = score_font.render("Score: " + str(score), True, yellow)
    display.blit(value, [0, 0])

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    display.blit(mesg, [width / 6, height / 3])

def draw_obstacles(obstacles):
    for obs in obstacles:
        pygame.draw.rect(display, red, [obs[0], obs[1], snake_block, snake_block])

def game_over_animation():
    for i in range(5):
        display.fill(red)
        pygame.display.update()
        time.sleep(0.2)
        display.fill(blue)
        pygame.display.update()
        time.sleep(0.2)

def start_screen():
    display.fill(blue)
    message("Press S to Start", yellow)
    pygame.display.update()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:  # Press 'S' to start
                    waiting = False

def gameLoop():  
    global snake_speed  # Make snake_speed global
    game_over = False
    game_close = False

    x1 = width / 2
    y1 = height / 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1
    score = 0

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    # Generate obstacles
    obstacles = [[random.randrange(0, width - snake_block), random.randrange(0, height - snake_block)] for _ in range(5)]

    start_time = time.time()  # Start the timer

    while not game_over:

        while game_close == True:
            game_over_animation()
            display.fill(blue)
            message("You Lost! Press C-Play Again or Q-Quit", red)
            Your_score(score)  # Display score
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0
                elif event.key == pygame.K_p:  # Pause the game
                    paused = True
                    while paused:
                        for event in pygame.event.get():
                            if event.type == pygame.KEYDOWN:
                                if event.key == pygame.K_p:
                                    paused = False

        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        display.fill(blue)  # Fill with background color
        pygame.draw.rect(display, green, [foodx, foody, snake_block, snake_block])
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(snake_block, snake_List)
        draw_obstacles(obstacles)  # Draw obstacles

        # Display score and timer
        Your_score(score)
        elapsed_time = int(time.time() - start_time)
        timer_display = score_font.render("Time: " + str(elapsed_time), True, yellow)
        display.blit(timer_display, [width - 150, 0])

        pygame.display.update()  # Update the display

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            Length_of_snake += 1
            score += 1  # Increment score
            
            # Increase speed every 5 points
            if Length_of_snake % 5 == 0:
                snake_speed += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

start_screen()  # Show start screen before game loop
gameLoop()  # Start the game loop
