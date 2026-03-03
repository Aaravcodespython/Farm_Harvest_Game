import os

os.environ["SDL_VIDEO_WINDOW_POS"] = f"{50},{80}"

import pgzrun
import random

WIDTH = 1200
HEIGHT = 600

vegetables = []
num_vegetables = 10
message = "Collect the Vegetables!"
score = 0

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
    screen.blit("cartoon_grass",(0,0))

    farmer.draw()

    for i in vegetables:
        i.draw()



pgzrun.go()