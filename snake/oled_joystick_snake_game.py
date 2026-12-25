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

def generate_food(snake):
    while True:
        fx = random.randrange(COLS)
        fy = random.randrange(ROWS)
        if (fx, fy) not in snake:
            return fx, fy

def reset_game():
    cx = COLS // 2
    cy = ROWS // 2
    snake = [(cx, cy)]
    dx, dy = 1, 0
    fx, fy = generate_food(snake)
    sleep_time = 1
    
    return cx, cy, snake, dx, dy, fx, fy, sleep_time

state = "ready"
last_move = ticks_ms()

previous_sw = sw.value()
raw_sw = previous_sw
last_sw_change = ticks_ms()
DEBOUNCE_MS = 30

cx, cy, snake, dx, dy, fx, fy, sleep_time = reset_game()

displayed_state = None

while True:
    xv = x.read_u16()
    yv = y.read_u16()
    
    current_sw = sw.value()
    pressed = False
    
    if current_sw != raw_sw:
        raw_sw = current_sw
        last_sw_change = ticks_ms()
        
    if ticks_diff(ticks_ms(), last_sw_change) >= DEBOUNCE_MS:
        if raw_sw != previous_sw:
            pressed = previous_sw == 1 and raw_sw == 0
            previous_sw = raw_sw
    
    if pressed:
        if state == "ready":
            state = "running"
            last_move = ticks_ms()
        elif state == "running":
            state = "paused"
        elif state == "paused":
            state = "running"
            last_move = ticks_ms()
        elif state in ("lost", "won"):
            cx, cy, snake, dx, dy, fx, fy, sleep_time = reset_game()
            state = "running"
            last_move = ticks_ms()
   
    if state != "running":
        if state != displayed_state:
            oled.fill(0)
        
            if state == "ready":
                oled.text("Press to start", 8, 28)
            elif state == "paused":
                oled.text("Paused", 40, 28)
            elif state == "lost":
                oled.text("Game Over", 28, 20)
                oled.text("Press to retry", 8, 36)
            elif state == "won":
                oled.text("You win!", 32, 20)
                oled.text("Press to replay", 8, 36)
            
            oled.show()
            displayed_state = state
        
        sleep(.02)
        continue
    
    displayed_state = "running"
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
        state = "lost"
        continue
    if (cx, cy) in snake[:-1]:
        state = "lost"
        continue
    
    snake.insert(0, (cx, cy))
    if (cx, cy) == (fx, fy):
        if len(snake) == COLS * ROWS:
            state = "won"
            continue
        fx, fy = generate_food(snake)
        sleep_time = max(0.05, sleep_time * 0.9)
    else:
        snake.pop()
    
    oled.fill(0)
    for sx, sy in snake:
        oled.fill_rect(sx * CELL, sy * CELL, CELL, CELL, 1)
    oled.rect(fx * CELL, fy * CELL, CELL, CELL,1)
    oled.show()
