#include <Servo.h>

#define NUM_SERVOS 12
const int servoPins[NUM_SERVOS] = { 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 };
Servo servos[NUM_SERVOS];

void setup() {
  Serial.begin(57600);
  for (int i = 0; i < NUM_SERVOS; i++) {
    servos[i].attach(servoPins[i]);
    servos[i].write(90);
  }
  Serial.println("** RAPIRO ready **");
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    Serial.print("Rx: "); Serial.println(cmd);  // 受信した文字列をまるごと表示

    if (cmd.startsWith("#P")) {
      int idxS = cmd.indexOf('S');
      int idxA = cmd.indexOf('A');
      int idxT = cmd.indexOf('T');
      if (idxS >= 0 && idxA > idxS && idxT > idxA) {
        int id    = cmd.substring(idxS + 1, idxA).toInt();
        int angle = cmd.substring(idxA + 1, idxT).toInt();
        int time  = cmd.substring(idxT + 1).toInt();
        Serial.print("→ id="); Serial.print(id);
        Serial.print(" angle="); Serial.println(angle);

        if (id >= 0 && id < NUM_SERVOS && angle >= 0 && angle <= 180) {
          servos[id].write(angle);
        }
      }
    }
  }
}
