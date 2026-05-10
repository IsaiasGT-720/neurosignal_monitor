#include <Arduino.h>

#define DOUT_PIN 9
#define SCLK_PIN 8
#define PDWN_PIN 4

void resetADS() {

    digitalWrite(PDWN_PIN, LOW);
    delay(100);

    digitalWrite(PDWN_PIN, HIGH);
    delay(100);

    digitalWrite(SCLK_PIN, LOW);
}

long readADS1232() {

    long value = 0;

    unsigned long timeout = millis();

    while (digitalRead(DOUT_PIN) == HIGH) {

        if (millis() - timeout > 1000) {

            Serial.println("TIMEOUT");

            resetADS();

            return 0;
        }
    }

    for (int i = 0; i < 24; i++) {

        digitalWrite(SCLK_PIN, HIGH);
        delayMicroseconds(2);

        value <<= 1;

        if (digitalRead(DOUT_PIN))
            value++;

        digitalWrite(SCLK_PIN, LOW);
        delayMicroseconds(2);
    }

    digitalWrite(SCLK_PIN, HIGH);
    delayMicroseconds(2);
    digitalWrite(SCLK_PIN, LOW);

    if (value & 0x800000)
        value |= 0xFF000000;

    return value;
}

void setup() {

    Serial.begin(115200);

    pinMode(DOUT_PIN, INPUT);
    pinMode(SCLK_PIN, OUTPUT);
    pinMode(PDWN_PIN, OUTPUT);

    resetADS();

    Serial.println("START");
}

void loop() {

    long val = readADS1232();

    Serial.println(val);

    delay(10);
}