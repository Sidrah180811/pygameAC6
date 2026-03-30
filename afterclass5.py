import pygame 
import random 
import math
 
pygame.init()
screen = pygame.display.set_mode((800,500))
background = pygame.image.load("snakegamebg.jpg")
pygame.display.set_caption("snake game")

playerIMG = pygame.image.load("snake.png")
playerX= 370
playerY= 380
playerX_change= 0

appleIMG= []
appleX= []
appleY=[]

for i in range (5):
    appleIMG.append(pygame.image.load("apple.jpg"))
    appleX.append(random.randint(0,736))
    appleY.append(random.randint(50,150))
    
score_value= 0
font= pygame.font.SysFont("Times New Roman",32)

over_font= pygame.font.SysFont("Times New Roman",64)

def show_score():
    score = font.render("Score: " + str(score_value), True, (255,255,255))
    screen.blit(score, (10,10))

def game_over_text():
    over_text = over_font.render("GAME OVER!", True, (255,255,255))
    screen.blit(over_text, (200,250))

def player(x,y):
    screen.blit(playerIMG, (x,y))

def apple(x,y,i):
    screen.blit(appleIMG[i], (x,y))

def isCollision(appleX, appleY, playerX, playerY):
    distance = math.sqrt(math.pow(appleX-playerX, 2)+ math.pow(appleY-playerY, 2))
    if distance <27:
        return True
    else:
        return False
    
running = True 
while running:
    screen.fill ((0,0,0))
    screen.blit(background, (0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type== pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_UP:
                playerY_change = -5
            if event.key == pygame.K_DOWN:
                playerY_change = 5

running = True 
while running:
    screen.fill ((0,0,0))
    screen.blit(background, (0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type== pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_UP:
                playerY_change = -5
            if event.key == pygame.K_DOWN:
                playerY_change == 5
            

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change= 0

    playerX += playerX_change
    if playerX <=0:
        playerX = 0
    elif playerX >=736:
        playerX = 736

    playerY += playerY_change
    if playerY<=0:
        playerY = 0
    elif playerY >= 450:
        playerY = 450

        
        collision = isCollision(appleX[i], appleY[i], playerX, playerY)
        if collision:
            playerY= 380
            score_value += 1
            appleX[i] = random.randint(0,736)
            appleY[i] = random.randint(50, 150)

        apple(appleX[i], appleY[i], i)
    

    player(playerX, playerY)
    show_score()
    pygame.display.update()