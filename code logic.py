import machine
import utime
import math

# --- CONFIGURATION ---
# Tune these to match the motor speeds (Servo 0 was faster, so we reduced it)
SPEED_0 = 100
SPEED_1 = -76

# --- SETUP PINS ---
servos = [machine.PWM(machine.Pin(i)) for i in range(5)]
for s in servos:
    s.freq(50)

# Ultrasonic Sensor Pins
trig = machine.Pin(14, machine.Pin.OUT)
echo = machine.Pin(15, machine.Pin.IN)

# --- HELPER FUNCTIONS ---

def set_servo_angle(pwm, angle):
    # Standard 0-180 degree mapping
    duty = int((angle / 180) * (8192 - 1638) + 1638)
    pwm.duty_u16(duty)

def set_continuous_speed(pwm, speed):
    # speed: -100 to 100 (0 is stop)
    duty = int(4915 + (speed * 32)) 
    pwm.duty_u16(duty)

def get_distance():
    trig.low()
    utime.sleep_us(2)
    trig.high()
    utime.sleep_us(10)
    trig.low()
    
    duration = machine.time_pulse_us(echo, 1, 30000)
    
    if duration < 0:
        return 999 
    
    distance = (duration * 0.0343) / 2
    return distance

# --- INITIAL STATE ---
# Servos 0 & 1: Start spinning
set_continuous_speed(servos[0], SPEED_0)  
set_continuous_speed(servos[1], SPEED_1)

# State Variables
servo_34_state = "UP" 
last_state_change = utime.ticks_ms()

# Initial Position for lifting servos
set_servo_angle(servos[3], 90)
set_servo_angle(servos[4], 90)

print("System Running...")

while True:
    # 1. CHECK SENSOR
    dist = get_distance()
    
    # --- SAFETY STOP LOGIC ---
    if dist < 40:
        print(f"Obstacle Detected! ({int(dist)} cm) - STOPPING")
        
        # Stop the spinning motors
        set_continuous_speed(servos[0], 0)
        set_continuous_speed(servos[1], 0)
        
        start_pause = utime.ticks_ms()
        
        # Wait here until obstacle is gone
        while dist < 40:
            utime.sleep_ms(100)
            dist = get_distance()
            
        paused_duration = utime.ticks_diff(utime.ticks_ms(), start_pause)
        last_state_change = utime.ticks_add(last_state_change, paused_duration)
        
        print("Path Clear - Resuming...")
        # Restart motors
        set_continuous_speed(servos[0], SPEED_0)
        set_continuous_speed(servos[1], SPEED_1)

    # --- NORMAL OPERATION ---
    current_time = utime.ticks_ms()

    # 2. SERVO 2: 60 to 120 Degrees (Oscillation)
    oscillation = (math.sin(current_time / 500) + 1) / 2 
    
    # Formula: Start Angle + (Value * Range)
    # Range is 120 - 60 = 60 degrees
    angle_2 = 60 + (oscillation * 60)
    set_servo_angle(servos[2], angle_2)

    # 3. SERVOS 3 & 4: 10s Down / 3s Up
    time_passed = utime.ticks_diff(current_time, last_state_change)

    if servo_34_state == "UP":
        if time_passed > 10000: # 10 Seconds
            print("Servos 3 & 4: Going DOWN")
            set_servo_angle(servos[3], 0)
            set_servo_angle(servos[4], 0)
            servo_34_state = "DOWN"
            last_state_change = current_time

    elif servo_34_state == "DOWN":
        if time_passed > 3000: # 3 Seconds
            print("Servos 3 & 4: Going UP")
            set_servo_angle(servos[3], 90)
            set_servo_angle(servos[4], 90)
            servo_34_state = "UP"
            last_state_change = current_time

    utime.sleep_ms(20)