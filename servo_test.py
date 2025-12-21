import time

from machine import Pin, PWM

led = Pin('LED', Pin.OUT)
led.on()

servo = PWM(Pin(0))
servo.freq(50)

try:
    servo.duty_ns(1_500_000)
    time.sleep(5)
    
finally:
    servo.deinit()
    led.off()
