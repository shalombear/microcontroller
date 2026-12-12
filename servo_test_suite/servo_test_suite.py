import time
from machine import Pin, PWM, I2C
import ssd1306

led = Pin('LED', Pin.OUT)
led.on()

SERVO_MIN_NS = 1_000_000
SERVO_CENTER_NS = 1_500_000
SERVO_MAX_NS = 2_000_000

i2c = I2C(0, sda=Pin(16), scl = Pin(17), freq=400_000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def clear_oled():
    oled.fill(0)
    oled.show()

oled.text('Display on', 0, 0)
oled.show()
time.sleep(1)

oled.text('Starting motor', 0, 16)
oled.show()
time.sleep(1)

servo = PWM(Pin(0))
servo.freq(50)

angle_to_ns = lambda deg: SERVO_MIN_NS + int((max(0, min(180, deg) / 180)) * (SERVO_MAX_NS - SERVO_MIN_NS))

try:
    servo.duty_ns(1_500_000)
    time.sleep(5)
    
finally:
    oled.fill(0)
    oled.show()
    servo.deinit()
    led.off()
