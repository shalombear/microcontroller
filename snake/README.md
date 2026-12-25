# Snake

This project implements the classic Snake game on a Raspberry Pi Pico WH using a two-axis analog joystick for directional control and an OLED display for graphical output. The snake grows and progressively accelerates as it consumes food. The joystick's integrated pushbutton controls game startup, pause, resume, and restart.

## Hardware Components
1. Raspberry Pi Pico WH
2. UPS GPIO breakout board with rechargeable battery
3. Two-axis analog joystick module with integrated pushbutton
4. SSD1306 128 × 64 pixel I²C OLED display
5. Breadboard for shared power distribution
6. Dupont jumper wires
7. Micro-USB cable for programming and power

## Electrical Connections

### Power
- Pico powered through USB or the UPS battery module
- Breadboard 3.3 V rail supplied by Pico 3V3 OUT
- Breadboard negative rail tied to Pico GND
- Joystick and OLED share the 3.3 V supply and common ground

### Joystick
- 5V+ to breadboard 3.3 V rail
- GND to shared ground
- VRx to Pico GP27 (ADC1)
- VRy to Pico GP26 (ADC0)
- SW to Pico GP22 with internal pull-up resistor enabled
- Joystick powered at 3.3 V to keep analog outputs within Pico ADC voltage limits

### OLED Display
- VCC to breadboard 3.3 V rail
- GND to shared ground
- SDA to Pico GP16
- SCL to Pico GP17
- I²C controller 0
- I²C address: 0x3C

## Functional Behavior
1. Program startup: OLED displays a prompt to start the game.
2. Pressing the joystick button initiates gameplay.
3. The snake moves continuously across a 32 × 16 grid.
4. Each movement iteration:
   - reads both joystick axes
   - selects the dominant axis
   - updates the direction while preventing direct reversal
   - advances the snake by one cell
5. When the snake consumes food:
   - snake length increases by one cell
   - new food is generated at a randomly selected unoccupied cell
   - movement interval decreases by 10%, subject to a 50 ms minimum
6. Pressing the joystick button during gameplay pauses the game. Pressing it again resumes gameplay.
7. Collision with a wall or the snake's own body ends the game.
8. Occupying all 512 grid cells results in victory.
9. Upon defeat or victory, pressing the joystick button starts a new game.
10. Button input is debounced using a 30 ms stability interval.

## Purpose of Test
- Demonstrate analog input acquisition through ADC channels
- Implement graphical output through an I²C peripheral
- Apply joystick calibration and dominant-axis directional control
- Implement game-state management and collision detection
- Coordinate movement timing and debounced button input
- Demonstrate standalone operation using battery power

## Formal Hardware Documentation

### Netlist

#### POWER AND GROUND

NET GND:
    Pico.GND
    BB.GND_RAIL
    JOYSTICK.GND
    OLED.GND

NET +3V3:
    Pico.3V3_OUT
    BB.3V3_RAIL
    JOYSTICK.5V+
    OLED.VCC

#### JOYSTICK

NET JOYSTICK_X:
    Pico.GP27
    JOYSTICK.VRx

NET JOYSTICK_Y:
    Pico.GP26
    JOYSTICK.VRy

NET JOYSTICK_SW:
    Pico.GP22
    JOYSTICK.SW
    # Internal pull-up resistor enabled

#### OLED DISPLAY (SSD1306)

NET I2C0_SDA:
    Pico.GP16
    OLED.SDA

NET I2C0_SCL:
    Pico.GP17
    OLED.SCL

### Wiring Table

| Function           | Pico Pin | Net Name      | Destination Module / Pin | Notes                         |
|--------------------|----------|---------------|--------------------------|-------------------------------|
| Power supply       | 3V3 OUT  | +3V3          | BB 3.3 V rail            | Red wire                      |
| Common ground      | GND      | GND           | BB ground rail           | Black wire                    |
| Joystick power     | —        | +3V3          | Joystick 5V+             | Red wire; supplied at 3.3 V   |
| Joystick ground    | —        | GND           | Joystick GND             | Black wire                    |
| Joystick X-axis    | GP27     | JOYSTICK_X    | Joystick VRx             | Yellow wire; ADC1             |
| Joystick Y-axis    | GP26     | JOYSTICK_Y    | Joystick VRy             | Green wire; ADC0              |
| Joystick button    | GP22     | JOYSTICK_SW   | Joystick SW              | Blue wire; internal pull-up  |
| OLED power         | —        | +3V3          | OLED VCC                 | Red wire                      |
| OLED ground        | —        | GND           | OLED GND                 | Black wire                    |
| I²C data           | GP16     | I2C0_SDA      | OLED SDA                 | Orange wire                   |
| I²C clock          | GP17     | I2C0_SCL      | OLED SCL                 | White wire                    |
