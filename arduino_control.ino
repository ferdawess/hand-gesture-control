int leds[] = {2, 3, 4, 5, 6};

void setup() {

  Serial.begin(9600);

  for (int i = 0; i < 5; i++) {
    pinMode(leds[i], OUTPUT);
    digitalWrite(leds[i], LOW);
  }
}

void loop() {

  if (Serial.available() > 0) {

    String data = Serial.readStringUntil('\n');
    data.trim();

    if (data.length() == 5) {

      for (int i = 0; i < 5; i++) {
        digitalWrite(leds[i],
                     data[i] == '1' ? HIGH : LOW);
      }
    }
  }
}
