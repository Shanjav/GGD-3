import pgzrun
import random

HEIGHT=400
WIDTH=400
TITLE="HIT THE ALIEN"
message="HIT THE ALIEN TO WIN!!"
alien=Actor("target")
alien.pos=50,50

def draw():
    screen.clear()
    screen.fill(color="black")
    screen.draw.text(message, center=(200,20), fontsize=30,color="red")
    alien.draw()

def place_alien():
    alien.x=random.randint(50,350)
    alien.y=random.randint(50,350)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos):
        message="GOOD SHOT!!!"
        place_alien()
    
    else:
        message="BAD SHOT, LOSER"






pgzrun.go()