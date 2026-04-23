//imports the arduino core library allowing us to use the Arduino framework
#include <Arduino.h>
// IMPORTANT NOTE despite using the Arduino framework this method of coding is recognized by the RP2040 so it will work with the microcontroller

//defining each area from the schematic with a variable number to represent the pin they will be connected to.
#define STEP_PIN 2
#define DIR_PIN 3
#define EN_PIN 4

//the set up function is what happens immediately when the microcontroller starts up and will only run once
void setup()
{ // beginning of setup function
  
  //configuring pins all as outputs as the microcontroller will send signals to the motors
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(EN_PIN, OUTPUT);

  //Setting the serial communication speed to match the same speed as the raspberry pi 
  Serial.begin(115200);
  
  // Writing the enable drive to LOW actuall will enable the driver. It does this because most stepper drivers are active-LOW enable, meaning LOW means enable and HIGH means disable
  digitalWrite(EN_PIN, LOW);   // enable driver

  // writing the direction pin to high is done to set the direction. HIGH = clockwise and LOW = counterclockwise
  digitalWrite(DIR_PIN, HIGH); // set direction
} // end of setup function

// the loop function is one that will run forever constantly looping in order to perform tasks. Functions can be created outside of the loop function and then called in here.
void loop()
{ // beginning of loop function

  // testing motors
  // when step pin is set to high it will start moving and confirm that it is moving by displaying the message "motor is moving" then wait 500 miliseconds
  digitalWrite(STEP_PIN, HIGH);
  Serial.println("Motor is moving");
  delay(500);

  // then the step pin will be set to low and stop moving displaying the message "Motor is not moving" then wait another 500 miliseconds until it will restart the process
  digitalWrite(STEP_PIN, LOW);
  Serial.println("Motor is not moving");
  delay(500);
} // end of loop function