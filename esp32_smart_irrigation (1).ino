// ESP32 Smart Irrigation (demo)
// Pins
const int MOISTURE_PIN = 34; // analog
const int RELAY_PIN = 26;    // pump relay
// Config
const int DRY_THRESHOLD = 1800; // adjust based on your sensor
const int WET_THRESHOLD = 1300; // hysteresis to avoid flapping
// State
bool pumpOn = false;

void setup() {
  Serial.begin(115200);
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, LOW);
  delay(1000);
  Serial.println("ESP32 Smart Irrigation booting...");
}

void loop() {
  int moistureRaw = analogRead(MOISTURE_PIN);
  Serial.print("moisture_raw=");
  Serial.println(moistureRaw);

  if (!pumpOn && moistureRaw > DRY_THRESHOLD) {
    pumpOn = true;
    digitalWrite(RELAY_PIN, HIGH);
    Serial.println("PUMP=ON");
  } else if (pumpOn && moistureRaw < WET_THRESHOLD) {
    pumpOn = false;
    digitalWrite(RELAY_PIN, LOW);
    Serial.println("PUMP=OFF");
  }

  // TODO: send data to cloud via HTTP/MQTT (omitted in demo)
  delay(5000);
}
