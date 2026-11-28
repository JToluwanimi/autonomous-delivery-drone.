/*
 * Payload Servo Control — Autonomous Delivery Drone
 * Author: Toluwanimi Jesusina
 * Date: 2024
 * 
 * ARCHITECTURE: Companion Controller
 *   Pixhawk (AUX PWM Output) -> Arduino UNO (This code) -> MG996R Servo
 * 
 * HARDWARE:
 *   - Arduino UNO
 *   - MG996R Servo Motor (Pin 9)
 *   - Pixhawk AUX output to Arduino Pin 2 (trigger input)
 *   - Separate 5V BEC for servo (do NOT power servo from Arduino 5V)
 */

#include <Servo.h>

const int SERVO_PIN    = 9;
const int TRIGGER_PIN  = 2;
const int STATUS_LED   = 13;

const int DOOR_CLOSED_ANGLE   = 0;
const int DOOR_OPEN_ANGLE     = 90;
const int RELEASE_DURATION_MS = 3000;

Servo payloadServo;
volatile bool triggerReceived = false;

void onTriggerReceived() {
    triggerReceived = true;
}

void setup() {
    Serial.begin(9600);
    Serial.println("=== Payload Servo Control Initialized ===");

    payloadServo.attach(SERVO_PIN);
    payloadServo.write(DOOR_CLOSED_ANGLE);
    delay(500);

    pinMode(TRIGGER_PIN, INPUT);
    pinMode(STATUS_LED, OUTPUT);
    attachInterrupt(digitalPinToInterrupt(TRIGGER_PIN), onTriggerReceived, RISING);

    Serial.println("State: IDLE - Door closed. Awaiting trigger.");
}

void loop() {
    if (triggerReceived) {
        Serial.println("Trigger received. Releasing payload...");
        releasePayload();
        triggerReceived = false;
    }
    delay(50);
}

void releasePayload() {
    payloadServo.write(DOOR_OPEN_ANGLE);
    digitalWrite(STATUS_LED, HIGH);
    Serial.println("Door OPEN");
    delay(RELEASE_DURATION_MS);

    payloadServo.write(DOOR_CLOSED_ANGLE);
    digitalWrite(STATUS_LED, LOW);
    Serial.println("Door CLOSED. Payload released.");
    delay(500);
}
