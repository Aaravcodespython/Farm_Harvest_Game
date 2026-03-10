import os

os.environ["SDL_VIDEO_WINDOW_POS"] = f"{50},{80}"

import pgzrun
import random

WIDTH = 1200
HEIGHT = 600

vegetables = []
num_vegetables = 10
message = "Collect the Vegetables!"
collected = 0
next_vegetable = 0

farmer = Actor("cartoon_farmer")
farmer.pos = (600,300)

for i in range(num_vegetables):
    vegetable = Actor("cartoon_vegetables")
    vegetable.pos = (random.randint(50,1150),random.randint(50,550))
    vegetables.append(vegetable)

"""num = [10,15,8,56,285]
number = 0

for i in num:
    print(num[number])
    number += 1"""

"""places = ["london","wales","china","usa"]

for x in places:
    print(x)"""

def draw():
    global message

    screen.blit("cartoon_grass",(0,0))

    farmer.draw()

    num = 1
    for i in vegetables:
        i.draw()
        screen.draw.text(str(num),(i.x ,i.y+20),color="black")
        num += 1
    
    if collected == num_vegetables:
        message = "You collected all vegetables!"
        
    screen.draw.text(message,center = (WIDTH/3,50),color = "black",fontsize = 40)
    screen.draw.text(f"Vegetables Collected: {collected}",topright = (1100,40),color = "black",fontsize = 40)


def on_mouse_move(pos):
    farmer.pos = pos

def on_mouse_down(pos):
    global collected,next_vegetable

    if next_vegetable < num_vegetables:
        if vegetables[next_vegetable].collidepoint(pos):
            collected += 1
            vegetables[next_vegetable].pos = 2000,2000
            next_vegetable += 1    



pgzrun.go()
