import pygame
import random
import os
from Snake import Snake
from Food import Food
from Block import Block
from World import worlds

from tkinter import *
import tkinter.simpledialog

head_path = os.path.join('Assets','Images','head.png')
index3_path = os.path.join('Assets','Images','index3.jpg')
python_path = os.path.join( 'Assets','Images','python.jpg')
pygame.init()

width, height = 1000, 600
game_display = pygame.display.set_mode((width, height))
game_display.fill((15, 23, 42))
blist=[]

pygame.display.set_caption('Neon Snake Arcade')
img = pygame.image.load(head_path)
pygame.display.set_icon(img)
dirn = "right"
clock = pygame.time.Clock()
font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 35)
FPS = 25


def total(score, i):
    """ function for total score """
    return score + i * 10


# for highscore
highscorefile = open('highscore.txt', 'rt')
highscore = highscorefile.readline()
try:
    highscore = int(highscore)
except ValueError:
    highscore = 0
namehighscore = highscorefile.readline()
highscorefile.close()


def pause(scorestr):
    paused = True
    while paused:    
        showButton()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            keyp = action()
            if event.type == pygame.KEYDOWN or keyp != None:
                try:
                    if keyp == 'c' or event.key == pygame.K_c:
                        paused = False
                except:
                    pass
                try:
                    if keyp == 'q' or event.key == pygame.K_q:
                        print('quit')
                        pygame.quit()
                        quit()
                except:
                    pass
                    
        # Draw a pause modal card on screen
        modal_rect = pygame.Rect(200, 150, 400, 250)
        pygame.draw.rect(game_display, (30, 41, 59), modal_rect, border_radius=12)
        pygame.draw.rect(game_display, (34, 211, 238), modal_rect, 2, border_radius=12)
        
        # Pause header
        pause_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 36, bold=True)
        pause_text = pause_font.render("GAME PAUSED", True, (34, 211, 238))
        game_display.blit(pause_text, (400 - pause_text.get_width()//2, 185))
        
        # Score
        score_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 22, bold=True)
        score_val_text = score_font.render(f"Current {scorestr}", True, (248, 250, 252))
        game_display.blit(score_val_text, (400 - score_val_text.get_width()//2, 245))
        
        # Instructions
        inst_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 16)
        inst_text = inst_font.render("Press 'C' to Continue  |  'Q' to Quit", True, (148, 163, 184))
        game_display.blit(inst_text, (400 - inst_text.get_width()//2, 315))
        
        pygame.display.update()
        clock.tick(5)

def button(msg,x,y,w,h):
    mouse = pygame.mouse.get_pos()

    if x+w > mouse[0] > x and y+h > mouse[1] > y:
        pygame.draw.rect(game_display, (14, 116, 144), (x, y, w, h), border_radius=6)
        pygame.draw.rect(game_display, (34, 211, 238), (x, y, w, h), 2, border_radius=6)
    else:
        pygame.draw.rect(game_display, (30, 41, 59), (x, y, w, h), border_radius=6)
        pygame.draw.rect(game_display, (71, 85, 105), (x, y, w, h), 1, border_radius=6)
    
    smallText = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 14, bold=True)
    text = smallText.render(msg, True, (248, 250, 252))
    t = text.get_rect()
    t.center = ( (x+(w/2)), (y+(h/2)) )
    game_display.blit(text, t)

def intro():
    i=True
    while i:
        for event in pygame.event.get():
            keyp=action()
            if event.type==pygame.QUIT:
                pygame.quit()
                quit()
            if keyp!=None or event.type==pygame.KEYDOWN :
                try:
                    if keyp=='c' or event.key==pygame.K_c :
                        i=False
                except:
                    continue
        
        # Procedural neon title screen
        game_display.fill((15, 23, 42))
        
        # Draw retro grid background in the play area (0 to 800 x, 0 to 600 y)
        for x_pos in range(0, 800, 40):
            pygame.draw.line(game_display, (30, 41, 59), (x_pos, 0), (x_pos, 600), 1)
        for y_pos in range(0, 600, 40):
            pygame.draw.line(game_display, (30, 41, 59), (0, y_pos), (800, y_pos), 1)
            
        # Stylized glowing header logo card
        logo_rect = pygame.Rect(150, 140, 500, 200)
        pygame.draw.rect(game_display, (30, 41, 59), logo_rect, border_radius=12)
        pygame.draw.rect(game_display, (34, 211, 238), logo_rect, 3, border_radius=12)
        
        title_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 55, bold=True)
        sub_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 20, bold=False)
        
        title_glow = title_font.render("NEON SNAKE", True, (6, 182, 212))
        title_text = title_font.render("NEON SNAKE", True, (248, 250, 252))
        game_display.blit(title_glow, (400 - title_glow.get_width()//2 + 2, 175 + 2))
        game_display.blit(title_text, (400 - title_text.get_width()//2, 175))
        
        sub_text = sub_font.render("A Premium Retro Arcade Experience", True, (148, 163, 184))
        game_display.blit(sub_text, (400 - sub_text.get_width()//2, 255))
        
        message("Press 'C' to Begin the Game", (34, 211, 238), 115)
        message("Press 'Q' to Exit", (244, 63, 94), 165)
        
        # Author attribution tag
        author_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 16, italic=True)
        author_text = author_font.render("Developed by infiniteideas1", True, (100, 116, 139))
        game_display.blit(author_text, (400 - author_text.get_width()//2, 530))
        
        showButton()
        pygame.display.update()
        clock.tick(15)

def showButton():
    global blist
    blist = [] # Clear the button coordinate list each frame to prevent memory leak
    # Draw sidebar background
    pygame.draw.rect(game_display, (30, 41, 59), (800, 0, 200, 600))
    
    # Sidebar HUD Header
    header_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 22, bold=True)
    header_text = header_font.render("CONTROLS", True, (34, 211, 238))
    game_display.blit(header_text, (900 - header_text.get_width()//2, 25))
    
    # Action buttons
    button("Continue", 825, 80, 150, 35)
    blist.append((825, 80, 150, 35, 'c'))
    
    button("Pause", 825, 125, 150, 35)
    blist.append((825, 125, 150, 35, 'p'))
    
    button("Exit", 825, 170, 150, 35)
    blist.append((825, 170, 150, 35, 'q'))
    
    # Direction D-Pad
    button("Up", 875, 230, 50, 35)
    blist.append((875, 230, 50, 35, 'up'))
    
    button("Left", 820, 275, 50, 35)
    blist.append((820, 275, 50, 35, 'lt'))
    
    button("Down", 875, 275, 50, 35)
    blist.append((875, 275, 50, 35, 'dn'))
    
    button("Right", 930, 275, 50, 35)
    blist.append((930, 275, 50, 35, 'rt'))
    
    # Boost Engage
    button("Shift Boost", 825, 330, 150, 35)
    blist.append((825, 330, 150, 35, 'st'))
    
    # Border divider
    pygame.draw.line(game_display, (34, 211, 238), (800, 0), (800, 600), 4)

def action():
    global blist
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    for tup in blist:
        if tup[0] + tup[2] > mouse[0] > tup[0] and tup[1] + tup[3] > mouse[1] > tup[1]:
            if click[0] == 1:
                return tup[4]
    return None

def message(m, color, dispy=0):
    global font
    msg_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 22, bold=True)
    text = msg_font.render(m, True, color)
    t = text.get_rect()
    t.center = (400), (300) + dispy
    game_display.blit(text, t)


def food_collides_block(food_rect, blocks):
    """ Returns True if any of the blocks collide with the food """

    for block in blocks:
        if food_rect.colliderect(block.get_rect()):
            return True

    return False


def get_blocks(food_rect, n):
    """ Generates `n` blocks at random x, y """

    blocks = list()
    for i in range(n):
        block_x = round(random.randrange(0, (width)) / 10.0) * 10
        block_y = round(random.randrange(0, height) / 10.0) * 10

        block_width, block_height = 10, 10
        block = Block(block_x, block_y, block_width, block_height)

        # if the block collides with food, generate at other x, y.
        if food_rect.colliderect(block.get_rect()):
            i -= 1
            continue

        blocks.append(block)

    return blocks


def gameLoop():
    global dirn, k, highscore, namehighscore
    pyExit = False
    pyOver = False
    score = 0
    world_num = 0
    scorestr = "Score:0"
    # Initialize the game
    snake = Snake(200, 200, img)
    food = Food(int(width / 2), int(height / 2))
    blocks = worlds(width - 200, height, world_num)

    # Keeps track of the direction of the snake.
    dx, dy = 0, 0
    lossreason = ''

    while not pyExit:
        while pyOver:
            # Procedural drawing for game over screen
            game_display.fill((15, 23, 42))
            
            # Grid background
            for x_pos in range(0, 800, 40):
                pygame.draw.line(game_display, (30, 41, 59), (x_pos, 0), (x_pos, 600), 1)
            for y_pos in range(0, 600, 40):
                pygame.draw.line(game_display, (30, 41, 59), (0, y_pos), (800, y_pos), 1)
                
            # Modal frame
            modal_rect = pygame.Rect(150, 110, 500, 380)
            pygame.draw.rect(game_display, (30, 41, 59), modal_rect, border_radius=12)
            pygame.draw.rect(game_display, (244, 63, 94), modal_rect, 3, border_radius=12)
            
            over_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 48, bold=True)
            over_text = over_font.render("GAME OVER", True, (244, 63, 94))
            game_display.blit(over_text, (400 - over_text.get_width()//2, 140))
            
            # Display loss reason
            reason_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 20, bold=False)
            reason_text = reason_font.render(lossreason, True, (251, 146, 60))
            game_display.blit(reason_text, (400 - reason_text.get_width()//2, 210))
            
            # Display score
            score_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 24, bold=True)
            score_val_text = score_font.render("Your Final " + scorestr, True, (34, 211, 238))
            game_display.blit(score_val_text, (400 - score_val_text.get_width()//2, 260))
            
            # Action options
            inst_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 18)
            inst_text1 = inst_font.render("Press 'C' to Play Again", True, (248, 250, 252))
            inst_text2 = inst_font.render("Press 'Q' to Exit", True, (148, 163, 184))
            game_display.blit(inst_text1, (400 - inst_text1.get_width()//2, 320))
            game_display.blit(inst_text2, (400 - inst_text2.get_width()//2, 350))

            if totalscore > highscore:
                # write new highscore
                highscorefile = open('highscore.txt', 'wt')
                highscorefile.write(str(totalscore) + "\n")

                # name window
                def namewrite():
                    highscorefile.write(v.get())
                    scorewindow.destroy()

                scorewindow = Tk()
                scorewindow.geometry('300x100')
                frame = Frame(scorewindow, width=100, height=100)
                frame.pack()
                scorewindow.title("congratulations")

                Label(frame, text='You\'ve made the highscore!!!!').pack(side='top')
                v = StringVar()
                v.set("Player")
                textbox = Entry(frame, textvariable=v)
                textbox.pack(side='top')

                okbutton = Button(frame, text="ok", fg="black",
                                  bg="white", command=namewrite)
                okbutton.pack(side='bottom')

                scorewindow.mainloop()
                highscorefile.close()

                # incase user wants to countinue after creating highscore
                # to read his new score
                highscorefile = open('highscore.txt', 'rt')
                highscore = highscorefile.readline()
                highscore = int(highscore)
                namehighscore = highscorefile.readline()
                highscorefile.close()

            else:
                hs_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 18, bold=True)
                hs_text = hs_font.render(f"High Score: {highscore} by {namehighscore.strip()}", True, (251, 191, 36))
                game_display.blit(hs_text, (400 - hs_text.get_width()//2, 410))
                
            showButton()
            pygame.display.update()

            for event in pygame.event.get():
                keyp = action()
                if keyp != None or event.type == pygame.KEYDOWN:
                    try:
                        if keyp == 'q' or event.key == pygame.K_q:
                            pyExit = True
                            pyOver = False
                    except:
                        blank = []  # bypass the exception
                    try:
                        if keyp == 'c' or event.key == pygame.K_c:
                            gameLoop()
                    except:
                        blank = []  # bypass the exception
                        
        """ Events """
        #the conditions are modified to work with the buttons
        for event in pygame.event.get():
            keyp = action()
            # blank is not used anywhere
            # it is just used to jump the exception
            if event.type == pygame.QUIT:
                pyExit = True
            if event.type == pygame.KEYDOWN or keyp != None:
                try:
                    if keyp == 'lt' or event.key == pygame.K_LEFT and dirn != "right":
                        dirn = "left"
                        dx = -1
                        dy = 0
                except:
                    blank = []
                try:
                    if keyp == 'rt' or event.key == pygame.K_RIGHT and dirn != "left":
                        dirn = "right"
                        dx = 1
                        dy = 0
                except:
                    blank = []
                try:
                    if keyp == 'up' or event.key == pygame.K_UP and dirn != "down":
                        dirn = "up"
                        dy = -1
                        dx = 0
                except:
                    blank = []
                try:
                    if keyp == 'dn' or event.key == pygame.K_DOWN and dirn != "up":
                        dirn = "down"
                        dy = 1
                        dx = 0
                except:
                    blank = []
                try:
                    if keyp == 'p' or event.key == pygame.K_p:
                        pause(scorestr)
                except:
                    blank = []
                try:
                    if keyp == 'q' or event.key == pygame.K_q:
                        pygame.quit()
                        quit(0)
                except:
                    blank = []

        # level changer value
        if score > 10:
            score = 0
            world_num += 1
            blocks = worlds(width - 200, height, world_num)
            food.x, food.y = int(width / 2), int(height / 2)

        # Engage boost of pressing shift
        keyp=action()
        keyPresses = pygame.key.get_pressed()
        boost_speed = keyPresses[pygame.K_LSHIFT] or keyPresses[pygame.K_RSHIFT] or keyp=='st'

        # if boost_speed is true it will move 2 blocks in one gameloop
        # else it will just move one block
        iterations = [1]
        if boost_speed == 1:
            iterations.append(2)

        for i in iterations:
            """ Update snake """
            snake.move(dx, dy, 10)
            snake.check_boundary(width, height)

            snake_rect = snake.get_rect()
            food_rect = food.get_rect()

            """ Snake-Snake collision """
            if snake.ate_itself():
                pyOver = True
                lossreason = 'Oooops You Hit YOURSELF'
                

            """ Snake-Block collision """
            for block in blocks:
                block_rect = block.get_rect()
                if block_rect.colliderect(snake_rect):
                    pyOver = True
                    lossreason = 'Ooops You Hit a BLOCKER'
                    
            """ Snake-Food collision """
            # if snake collides with food, increase its length.
            if food_rect.colliderect(snake_rect):
                score += 1
                snake.increment_length()

                # generate food at random x, y.
                food.generate_food(width, height)

                # try generating the food at a position where blocks are not present.
                while food_collides_block(food.get_rect(), blocks):
                    food.generate_food(width - food.size, height - food.size)

            """ Draw """
            # Game board background (Midnight Slate)
            game_display.fill((15, 23, 42))
            
            # Draw subtle background grid in game play field
            for x_pos in range(0, 800, 20):
                pygame.draw.line(game_display, (30, 41, 59), (x_pos, 0), (x_pos, 600), 1)
            for y_pos in range(0, 600, 20):
                pygame.draw.line(game_display, (30, 41, 59), (0, y_pos), (800, y_pos), 1)
                
            showButton()

            # draw the food and snake.
            snake.draw(game_display, dirn, (0, 155, 0))
            food.draw(game_display, (0, 255, 0))

        # draw the blocks.
        for block in blocks:
            block.draw(game_display, (255, 0, 0))
            
        # Count and display HUD overlay inside playfield
        totalscore = total(score, world_num)
        scorestr = 'Score: ' + str(totalscore)
        levelstr = 'Level: ' + str(world_num + 1)
        
        hud_font = pygame.font.SysFont(["helvetica", "arial", "sans-serif"], 18, bold=True)
        # Translucent-like capsule container
        pygame.draw.rect(game_display, (30, 41, 59), (15, 15, 220, 36), border_radius=8)
        pygame.draw.rect(game_display, (34, 211, 238), (15, 15, 220, 36), 1, border_radius=8)
        
        hud_text = hud_font.render(f"{levelstr}   |   {scorestr}", True, (248, 250, 252))
        game_display.blit(hud_text, (30, 24))

        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()
    quit()


intro()
gameLoop()
