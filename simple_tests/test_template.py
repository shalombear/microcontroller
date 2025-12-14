import time

from machine import Pin

p_out = lambda x: Pin(x, Pin.OUT)

led = p_out('LED')
led.on()

try:
    time.sleep(5)
finally:
    led.off()