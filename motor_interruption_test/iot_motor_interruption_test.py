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

def sense_distance_cm(cm):
    trig.low()
    time.sleep_us(2)
    trig.high()
    time.sleep_us(10)
    trig.low()
    
    duration = time_pulse_us(echo, 1, 30000)
    distance = (duration * 0.0343) / 2
    
    return distance

try:
    start = time.ticks_ms()
    i = 0

    while time.ticks_diff(time.ticks_ms(), start) < 60000:
        d = sense_distance_cm(10)
        if d > 5:
            led_green.on()
            led_red.off()
            apply_step(halfstep[i % 8])
            time.sleep(0.005)
            i += 1
        else:
            led_green.off()
            led_red.on()

finally:
    led_green.off()
    for coil in coils:
        coil.value(0)
    led_red.off()
    led.off()
