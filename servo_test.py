import time

from machine import Pin, PWM

p_out = lambda x: Pin(x, Pin.OUT)

led = p_out('LED')
led.on()

servo = PWM(Pin(0))
servo.freq(50)
servo.duty_ns(1_500_000)

try:
    time.sleep(2)
#     servo.duty_ns(1_500_000)
#     time.sleep(2)
#     servo.duty_ns(2_000_000)
#     time.sleep(5)
finally:
    servo.deinit()
    led.off()
