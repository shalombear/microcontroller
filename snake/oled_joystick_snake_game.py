import random
from time import sleep, ticks_ms, ticks_diff
import ssd1306
from machine import Pin, ADC, I2C

# joystick
x = ADC(27)
y = ADC(26)
sw = Pin(22, Pin.IN, Pin.PULL_UP)

# OLED
i2c = I2C(0, sda=Pin(16), scl=Pin(17))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

oled.fill(0)
oled.show()

CELL = 4

COLS = 128 // CELL
ROWS = 64 // CELL

sleep_time = 1

def generate_food(snake):
    while True:
        fx = random.randrange(COLS)
        fy = random.randrange(ROWS)
        if (fx, fy) not in snake:
            return fx, fy

cx = COLS // 2
cy = ROWS // 2
snake = [(cx, cy)]

dx, dy = 1, 0

fx, fy = generate_food(snake)

state = "ready"
previous_sw = sw.value()
last_move = ticks_ms()

while 0 <= cx < COLS and 0 <= cy < ROWS:
    xv = x.read_u16()
    yv = y.read_u16()
    
    current_sw = sw.value()
    pressed = previous_sw == 1 and current_sw == 0
    previous_sw = current_sw
    
    if pressed:
        if state == "ready":
            state = "running"
        if state == "running":
            state = "paused"
        if state == "paused":
            state = "running"
    if state != "running":
        sleep(.02)
        continue
    now = ticks_ms()
    if ticks_diff(now, last_move) < sleep_time * 1000:
        sleep(0.02)
        continue
    
    last_move = now
    
    ax = xv - 33432
    ay = yv - 32279

    if abs(ax) >= abs(ay):
        if xv < 25000 and dx != -1:
            dx, dy = 1, 0
        elif xv > 40000 and dx!= 1:
            dx, dy = -1, 0
    else:
        if yv < 25000 and dy != -1:
            dx, dy = 0, 1
        elif yv > 40000 and dy != 1:
            dx, dy = 0, -1
        
    cx += dx
    cy += dy
    
    if not (0 <= cx < COLS and 0 <= cy < ROWS):
        break
    if (cx, cy) in snake[:-1]:
        break
    snake.insert(0, (cx, cy))
    if (cx, cy) == (fx, fy):
        fx, fy = generate_food(snake)
        sleep_time *= .9
    else:
        snake.pop()
    
    oled.fill(0)
    for sx, sy in snake:
        oled.fill_rect(sx * CELL, sy * CELL, CELL, CELL, 1)
    oled.rect(fx * CELL, fy * CELL, CELL, CELL,1)
    oled.show()
    
    sleep(sleep_time)
    
oled.fill(0)
oled.show()