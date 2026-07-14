#include <Arduino.h>
#include <Servo.h>

int camvalue;
int resetAngle = 90;


 Servo myServo;

void setup() {
  Serial.begin(115200);
  Serial.setTimeout(50);
  myServo.attach(10);
  
  // Sets servo to default angle
  myServo.write(resetAngle);
  delay(1000);
  
  while(Serial.available() > 0) {
    Serial.read();
  }
}

void loop() {
  if (Serial.available() > 0)
  {
    camvalue = Serial.parseInt();
    if(camvalue > 5 && camvalue <= 175)
    {
      myServo.write(camvalue);
    }
  
 }
}
