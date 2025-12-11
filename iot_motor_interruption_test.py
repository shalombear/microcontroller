import time

from machine import Pin, time_pulse_us

pout = lambda x: Pin(x, Pin.OUT)

led = pout('LED')
led.on()

led_green = pout(0)
led_red = pout(1)

trig = pout(14)
echo = Pin(15, Pin.IN)

motor1 = pout(2)
motor2 = pout(3)
motor3 = pout(4)
motor4 = pout(5)

coils = (motor1, motor2, motor3, motor4)

halfstep = []
for i in range(4):
    halfstep.append(tuple(1 if i == j else 0 for j in range(4)))
    halfstep.append(tuple(1 if i == j or i == (j-1)%4 else 0 for j in range(4)))
    
apply_step = lambda pattern: [coil.value(level) for coil, level in zip(coils, pattern)]

try:
    start = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), start) < 60000:
        apply_step(halfstep[i % 8])
        time.sleep(0.001)
        i += 1

finally:
    for coil in coils:
        coil.value(0)
    led.off()
