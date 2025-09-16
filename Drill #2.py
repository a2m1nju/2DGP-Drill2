import math
from pico2d import*

open_canvas()
grass = load_image('grass.png')
character = load_image('character.png')

def move_square():
    x = 400
    y = 90

    while x < 780 :
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.005)

    while y < 560 :
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y + 2
        delay(0.005)

    while x > 20 :
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x - 2
        delay(0.005)

    while y > 90 :
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y - 2
        delay(0.005)

    while x < 400:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.005)
    return

def move_circle():
    cx = 400
    cy = 300
    r = 210

    for i in range(0, 360):
        i = 270 + i
        x = cx + r * math.cos(math.radians(i))
        y = cy + r * math.sin(math.radians(i))

        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
    return


while True:
    move_square()
    move_circle()

close_canvas()