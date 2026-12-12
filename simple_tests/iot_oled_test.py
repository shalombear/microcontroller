import random
from time import sleep
from machine import Pin, ADC, I2C
import ssd1306

# OLED
i2c = I2C(0, sda=Pin(16), scl=Pin(17))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

oled.fill(0)
oled.show()

oled.text('OLED Test', 28, 0)
oled.hline(0, 10, 128, 1)
oled.vline(64, 10, 54, 1)
oled.show()
sleep(1)

oled.rect(4, 16, 24, 24, 1)
oled.fill_rect(36, 16, 24, 24, 1)
oled.show()
sleep(1)

oled.line(68, 16, 92, 40, 1)
oled.line(68, 40, 92, 16, 1)
oled.show()
sleep(1)

oled.ellipse(112, 28, 14, 14, 1, True)
oled.show()