#this line of code imports the library to allow the ability to control GPIO pins on the raspberry pi
import RPi.GPIO as GPIO
# IMPORTANT NOTE the reason the import is showing an error is because the library is only on the raspberry pi and not on standard computers

# this line will import the python library PySerial which allows pythong to communicate with devices over serial connections which for our case will be the UART pins
import serial
#importing the time library to set delays
import time 
# IMPORTANT NOTE the error on line 6 is due the same reason addressed on line 3

#this line establishes how we want to define the pins this method will allow us to refer to the actual GPIO numbers on the processor within the Pi
GPIO.setmode(GPIO.BCM)

#this line opens a serial communication connection. '/dev/serial0' is the serial port on the Pi and 115200 is the baud rate or communication speed moving at 115200 bits per second
ser = serial.Serial('/dev/serial0', 115200)
time.sleep(2) #this takes a moment in order to allow the raspberry pi to connect to the rp2040 and ensures nothing starts before the connection
#IMPORTANT NOTE We need to also set the baud rate on the RP2040 to 115200 as well in order to correctly interpret the serial data.

#defining each area from the schematic with a variable number to represent the pin they will be connected to.

#UART communication
UART_TX = 14
UART_RX = 15

#Buttons
START_BUTTON = 5
HOME_BUTTON = 6

#Safety
ESTOP = 17

#LCD Control
LCD_BL = 18
LCD_CS = 8
LCD_DIN = 10
LCD_CLK = 11
LCD_DC = 25
LCD_RST = 27

#defining inputs and outputs for each pin using the RPi.GPIO Library
# Inputs
GPIO.setup(START_BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(HOME_BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(ESTOP, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Outputs
GPIO.setup(LCD_BL, GPIO.OUT)
GPIO.setup(LCD_CS, GPIO.OUT)
GPIO.setup(LCD_DC, GPIO.OUT)
GPIO.setup(LCD_RST, GPIO.OUT)

#creating a function in order to recieve completion feedback from the RP2040
def wait_for_done():
    """Wait until RP2040 sends DONE"""
    while True:
        if ser.in_waiting:
            response = ser.readline().decode().strip()
            if response == "DONE":
                break

#creating a function to take the photos
def take_photos():
    print("Taking photos...")
    # Placeholder for camera code
    time.sleep(1) # a delay to give the raspberry pi to finish taking the photos


def turn_table():
    print("Rotating turntable 360°...")
    # this sends the command to the RP2040 in order to start the turn table moving.
    ser.write(b"TURN_360\n")
    #since we want to take the photos as the turn table is moving we need to call the function for the photos within the function for the turn table
    take_photos()
    #the function here is added to wait for the entire 360 degree motion of the turn table to stop in order to continue on to movinf the camera up
    wait_for_done()

#creating a function to tell the RP2040 to start moving the rail camera
def move_camera():
    print("Moving camera 15°...")
    #this sends the command to the RP2040 to start moving the camera rail
    ser.write(b"CAM_15\n")
    #the function here is added to wait for the camera to move the full 15 degrees and then stop in order to continue on to movinf the camera up
    wait_for_done()

#testing the buttons
#the buttons read as LOW when pressed because of it being a pull up resistor
if GPIO.input(START_BUTTON) == GPIO.LOW:
    print("Start button pressed")
    for i in range(12): #the 12 here is just a placeholder until we find out how many times this will need to be repeated for the full scan. Currently it will run the code 12 times then stop
        #letting us know what step we are on in the scan
        print(f"Scan step {i+1}")
        #runs the turn table funciton first and since we added the photo function within it will also take the photos
        turn_table()
        #runs the function to have the camera rail move.
        move_camera()
    
    

if GPIO.input(HOME_BUTTON) == GPIO.LOW:
    print("Home button pressed")