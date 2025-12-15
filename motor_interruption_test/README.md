# IoT Motor Interruption Test

This integration test verifies coordinated behavior between a stepper motor, an ultrasonic distance sensor, and two indicator LEDs. The program drives the motor continuously while distance is clear and interrupts motor motion when an object is detected within a fixed threshold. The Pico’s onboard LED signals that the program is active.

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
   - red LED turns on
   - green LED turns off
   - motor coils do not advance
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

## Formal Hardware Documentation

### Netlist

#### POWER AND GROUND

NET GND:
    Pico.GND
    PSB.GND
    ULN2003.GND
    HC_SR04.GND
    LED_GREEN.CATHODE
    LED_RED.CATHODE
    R2.2       # lower node of echo divider

NET +5V:
    PSB.5V_OUT
    ULN2003.VCC
    HC_SR04.VCC

NET +3V3_LOGIC:
    Pico.3V3   # internal Pico reference for GPIO logic (no external wiring)

#### ULTRASONIC SENSOR (HC-SR04 STYLE)

NET TRIG:
    Pico.GP14
    HC_SR04.TRIG

#### Voltage divider: R1 (top), R2 (bottom), midpoint to Pico GP15

NET ECHO_5V:
    HC_SR04.ECHO
    R1.1       # R1 top end

NET ECHO_MID:
    R1.2       # R1 bottom end
    R2.1       # R2 top end
    Pico.GP15  # echo input (3.3 V level)

#### MOTOR DRIVER (ULN2003 + 28BYJ-48)

NET STEPPER_IN1:
    Pico.GP2
    ULN2003.IN1

NET STEPPER_IN2:
    Pico.GP3
    ULN2003.IN2

NET STEPPER_IN3:
    Pico.GP4
    ULN2003.IN3

NET STEPPER_IN4:
    Pico.GP5
    ULN2003.IN4

NET STEPPER_COILS:
    ULN2003.MOTOR_HEADER
    28BYJ48.MOTOR_CONNECTOR
    # (Coil connections are internal to harness; no separate nets here)

#### INDICATOR LEDS

NET LED_GREEN_ANODE:
    Pico.GP0
    R3.1       # resistor in series with green LED

NET LED_GREEN_SERIES:
    R3.2
    LED_GREEN.ANODE

NET LED_RED_ANODE:
    Pico.GP1
    R4.1       # resistor in series with red LED

NET LED_RED_SERIES:
    R4.2
    LED_RED.ANODE

#### ONBOARD LED (PICO)

NET LED_ONBOARD:
    Pico.LED_PIN_INTERNAL
    # No external wiring; controlled as Pin("LED")

### Wiring Table

| Function               | Pico Pin   | Net Name          | Destination Module / Pin          | Notes                                      |
|------------------------|------------|-------------------|-----------------------------------|--------------------------------------------|
| Green LED control      | GP0        | LED_GREEN_ANODE   | R3.1                              | Series resistor R3 then D1 anode           |
| Red LED control        | GP1        | LED_RED_ANODE     | R4.1                              | Series resistor R4 then D2 anode           |
| Stepper IN1            | GP2        | STEPPER_IN1       | ULN2003 IN1                       | First coil control                         |
| Stepper IN2            | GP3        | STEPPER_IN2       | ULN2003 IN2                       | Second coil control                        |
| Stepper IN3            | GP4        | STEPPER_IN3       | ULN2003 IN3                       | Third coil control                         |
| Stepper IN4            | GP5        | STEPPER_IN4       | ULN2003 IN4                       | Fourth coil control                        |
| Ultrasonic TRIG        | GP14       | TRIG              | HC-SR04 TRIG                      | 10 µs pulse from Pico                      |
| Ultrasonic ECHO (3.3V) | GP15       | ECHO_MID          | R1.2, R2.1 (divider midpoint)     | 10 k/10 k divider from 5 V echo            |
| Pico ground            | GND        | GND               | BB ground rail, PSB GND, ULN2003, HC-SR04, LEDs | Single shared ground node         |
| Breadboard 5 V rail    | —          | +5V               | PSB 5V_OUT, ULN2003 VCC, HC-SR04 VCC | External 5 V supply via PSB             |
| Echo 5 V from sensor   | —          | ECHO_5V           | HC-SR04 ECHO, R1.1                | Top of divider                             |
| Divider bottom         | —          | GND               | R2.2                              | Bottom of divider to ground                |
| Green LED anode        | —          | LED_GREEN_SERIES  | R3.2, D1 anode                    | After resistor                             |
| Green LED cathode      | —          | GND               | D1 cathode                        | To ground rail                             |
| Red LED anode          | —          | LED_RED_SERIES    | R4.2, D2 anode                    | After resistor                             |
| Red LED cathode        | —          | GND               | D2 cathode                        | To ground rail                             |
| Motor header           | —          | STEPPER_COILS     | ULN2003 MOTOR_HEADER, 28BYJ-48   | Standard 5-pin harness                     |
| Onboard LED            | “LED” pin  | LED_ONBOARD       | —                                 | Controlled purely in software              |
