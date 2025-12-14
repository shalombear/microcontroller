# iot_mtor_interruption_test: System Description

## Overview
This integration test verifies coordinated behavior between a stepper motor, an ultrasonic distance sensor, and two indicator LEDs. The program drives the motor continuously while distance is clear and interrupts motor motion when an object is detected within a fixed threshold. The Pico’s onboard LED signals program activity.

## Hardware Components
1. Raspberry Pi Pico WH  
2. ULN2003 stepper driver board  
3. 28BYJ-48 5 V stepper motor  
4. HC-SR04 ultrasonic sensor (5 V)  
5. Two discrete LEDs with series resistors  
6. Breadboard power supply module providing regulated 5 V from external source  
7. Shared ground between Pico, sensor, driver board, LEDs, and power supply  

## Electrical Connections

### Power
- Breadboard 5 V rail supplied by external regulated 5 V source  
- Breadboard ground rail tied to Pico ground pin  
- All modules share this common ground  

### Ultrasonic Sensor
- VCC to 5 V rail  
- GND to shared ground  
- TRIG to Pico GP14  
- ECHO to Pico GP15 through a 10 kΩ resistor divider reducing 5 V to 3.3 V  

### Stepper Motor
- Motor connected to ULN2003 driver board  
- ULN2003 VCC to 5 V rail  
- ULN2003 GND to shared ground  
- IN1 to Pico GP2  
- IN2 to Pico GP3  
- IN3 to Pico GP4  
- IN4 to Pico GP5  

### Indicator LEDs
- Green LED anode: Pico GP0 through series resistor  
- Red LED anode: Pico GP1 through series resistor  
- LED cathodes to shared ground  

### Onboard LED
- Controlled as `Pin("LED")`  
- Lights when program begins  
- Turned off on termination in the `finally` block  

## Functional Behavior
1. Program startup: onboard LED turns on immediately.  
2. Main loop runs for 60 seconds.  
3. Each iteration measures distance via the ultrasonic sensor.  
4. If distance is below threshold:  
   - motor coils are released  
   - red LED turns on  
   - green LED turns off  
5. If distance is above threshold:  
   - one half-step of the motor is applied  
   - fixed step delay controls speed  
   - green LED turns on  
   - red LED turns off  
6. On any exit condition:  
   - motor coils released  
   - all external LEDs off  
   - onboard LED off  

## Purpose of Test
- Demonstrate integrated sensing and actuation  
- Validate safe shutdown through `try` and `finally`  
- Verify consistent timing and GPIO coordination under load  
- Establish a foundation for more advanced control logic 
