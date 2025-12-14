import time

from machine import Pin, time_pulse_us

pout = lambda x: Pin(x, Pin.OUT)

led = pout('LED')
led.on()
    
led_green = pout(0)
led_red = pout(1)

trig = pout(14)
echo = Pin(15, Pin.IN)

try:
    start = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), start) < 60000:
        trig.low()
        time.sleep_us(2)
        trig.high()
        time.sleep_us(10)
        trig.low()
        
        duration = time_pulse_us(echo, 1, 30000)
        
        distance = (duration * 0.0343) / 2
        if distance < 5:
            led_red.on()
            led_green.off()
        else:
            led_red.off()
            led_green.on()
            
        time.sleep(0.005)
finally:
    led_green.off()
    led_red.off()
    led.off()
