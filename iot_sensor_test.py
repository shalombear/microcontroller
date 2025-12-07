import time

from machine import Pin, time_pulse_us

pout = lambda x: Pin(x, Pin.OUT)

led = pout('LED')
led0 = pout(15)

trig = pout(2)
echo = Pin(3, Pin.IN)

led.on()
start = time.ticks_ms()

while time.ticks_diff(time.ticks_ms(), start) < 60000:
    trig.low()
    time.sleep_us(2)
    trig.high()
    time.sleep_us(10)
    trig.low()
    
    duration = time_pulse_us(echo, 1, 30000)
    
    if duration > 0:
        distance = (duration * 0.0343) / 2
        if distance < 4:
            led0.on()
        else:
            led0.off()
            
    else:
        led0.off()
        
    time.sleep(0.05)

led.off()