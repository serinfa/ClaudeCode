// ============================================================================
//  캔위성 온습도·기압 센서 단독 점검 (EnvOnly) — 보라색 AHT20 + BMP280 모듈
//
//  보라색 모듈 하나만 확인하는 간단한 예제예요. Wi-Fi 를 쓰지 않고, 탭도 이 파일 하나뿐이에요.
//  다른 센서·카메라·GPS 는 꽂혀 있어도, 빼도 괜찮아요.
//
//  연결: 보라색 모듈 VDD(빨강)·SDA(초록)·GND(검정)·SCL(주황) → 쉴드의 IIC 단자
//        (모듈의 핀 글자 순서: VDD · SDA · GND · SCL)
//
//  사용법
//    1) 이 폴더(EnvOnly)째 Arduino IDE 로 열어 업로드
//       (라이브러리: Adafruit AHTX0, Adafruit BMP280 Library)
//    2) 시리얼 모니터 115200 을 열면 1초마다 상태가 나와요.
//    3) 직접 확인해 보기
//       · 모듈에 입김을 "호~" 불면 → 습도가 확 올라가요 (AHT20 정상)
//       · 손가락으로 모듈을 살짝 잡으면 → 온도가 천천히 올라가요
//       · 캔위성을 머리 위로 들어 올리면 → 고도가 +1~2 m 바뀌어요 (BMP280 정상)
//    4) 보낼 글자:  z = 지금 높이를 0 m 로,  s = 처음부터 다시 검사,  h = 도움말
//
//  LED 매트릭스 (USB 없이 배터리만 꽂아도 볼 수 있어요)
//    켜면 1초 모두 켜짐(LED 점검) → 아래 화면이 계속 돌아가요
//    [1 ✓] / [1 ✗]   1번 = AHT20 (온도·습도) 정상 / 실패
//    [2 ✓] / [2 ✗]   2번 = BMP280 (기압·고도) 정상 / 실패
//    [1 !] / [2 !]   응답은 하는데 값이 이상해요
//    큰 ✓            둘 다 정상
//    큰 ✗            둘 다 응답 없음 → 보라색 모듈 선 전체(전원, IIC 단자)를 확인
// ============================================================================
#include <Wire.h>
#include <Arduino_LED_Matrix.h>
#include <Adafruit_AHTX0.h>
#include <Adafruit_BMP280.h>

ArduinoLEDMatrix matrix;
Adafruit_AHTX0 aht;
Adafruit_BMP280 bmp;

enum Result { NOT_FOUND, BAD_VALUE, OK };
Result ahtResult = NOT_FOUND, bmpResult = NOT_FOUND;
bool ahtReady = false, bmpReady = false;
uint8_t bmpAddr = 0;

float ahtTemp = NAN, ahtHum = NAN;
float bmpTemp = NAN, bmpPress = NAN;
float basePress = NAN;                 // 고도 0 m 기준 기압 (z 를 보내면 다시 잡음)
float humMin = 999, humMax = -999;     // 입김 시험: 습도가 얼마나 움직였는지

// ---------------------------------------------------------------- LED 매트릭스
const uint8_t ICON_OK[8] = {   // ✓
  0b00000000, 0b00000001, 0b00000011, 0b10000110, 0b11001100, 0b01111000, 0b00110000, 0b00000000};
const uint8_t ICON_NG[8] = {   // ✗
  0b10000001, 0b11000011, 0b01100110, 0b00111100, 0b00111100, 0b01100110, 0b11000011, 0b10000001};
const uint8_t ICON_WARN[8] = { // !
  0b00011000, 0b00011000, 0b00011000, 0b00011000, 0b00011000, 0b00000000, 0b00011000, 0b00011000};
const uint8_t DIGIT[3][5] = {{0, 0, 0, 0, 0}, {2, 6, 2, 2, 7}, {7, 1, 7, 4, 7}};  // 1, 2 만 씀

uint8_t frame[8][12];

void drawIcon(const uint8_t icon[8], int col) {
  for (int r = 0; r < 8; r++)
    for (int c = 0; c < 8; c++)
      if (icon[r] & (0x80 >> c) && col + c < 12) frame[r][col + c] = 1;
}

void drawDigit(int d, int col) {
  for (int r = 0; r < 5; r++)
    for (int c = 0; c < 3; c++)
      if (DIGIT[d][r] & (4 >> c)) frame[r + 1][col + c] = 1;
}

const uint8_t* iconFor(Result r) { return r == OK ? ICON_OK : r == BAD_VALUE ? ICON_WARN : ICON_NG; }

unsigned long ledNext = 0;
int ledStep = 0;
void ledTick() {
  if (millis() < ledNext) return;
  memset(frame, 0, sizeof(frame));
  switch (ledStep % 3) {
    case 0: drawDigit(1, 0); drawIcon(iconFor(ahtResult), 4); ledNext = millis() + 1000; break;  // [1 ✓]
    case 1: drawDigit(2, 0); drawIcon(iconFor(bmpResult), 4); ledNext = millis() + 1000; break;  // [2 ✓]
    case 2:                                                                                    // 종합
      if (ahtResult == OK && bmpResult == OK) drawIcon(ICON_OK, 2);
      else if (ahtResult == NOT_FOUND && bmpResult == NOT_FOUND) drawIcon(ICON_NG, 2);
      else drawIcon(ICON_WARN, 2);
      ledNext = millis() + 1500;
      break;
  }
  matrix.renderBitmap(frame, 8, 12);
  ledStep++;
}

// ---------------------------------------------------------------- I2C
bool present(uint8_t addr) {
  Wire.beginTransmission(addr);
  return Wire.endTransmission() == 0;
}

void scanI2C() {
  Serial.print("I2C 에서 찾은 주소:");
  int found = 0;
  for (uint8_t addr = 1; addr < 127; addr++) {
    if (present(addr)) {
      Serial.print(" 0x"); Serial.print(addr, HEX);
      if (addr == 0x38) Serial.print("(AHT20)");
      else if (addr == 0x76 || addr == 0x77) Serial.print("(BMP280)");
      else if (addr == 0x68 || addr == 0x69) Serial.print("(MPU6050)");
      else if (addr == 0x30) Serial.print("(카메라)");
      found++;
    }
  }
  if (found == 0) Serial.print(" 하나도 없어요!");
  Serial.println();

  bool a = present(0x38), b = present(0x76) || present(0x77);
  if (!a && !b) {
    Serial.println("  → 보라색 모듈이 통째로 응답하지 않아요. 이렇게 확인하세요:");
    Serial.println("     · 빨강 VDD, 검정 GND 선이 빠지지 않았나요? (전원이 없으면 둘 다 안 보여요)");
    Serial.println("     · 4선이 쉴드의 IIC 단자에 꽂혀 있나요?");
    Serial.println("     · 모듈 핀 글자 순서 VDD·SDA·GND·SCL 대로 꽂았나요? SDA(초록)·SCL(주황)이 바뀌지 않았나요?");
    Serial.println("     · 쉴드가 보드에 끝까지 꽂혀 있나요?");
  } else if (!a) {
    Serial.println("  → BMP280 은 보이는데 AHT20(0x38) 만 안 보여요. 같은 모듈이라 배선은 맞아요. 모듈 불량일 수 있어요");
  } else if (!b) {
    Serial.println("  → AHT20 은 보이는데 BMP280(0x76/0x77) 만 안 보여요. 같은 모듈이라 배선은 맞아요. 모듈 불량일 수 있어요");
  }
}

// ---------------------------------------------------------------- 센서 시작
void startAHT() {
  ahtReady = present(0x38) && aht.begin();
}

void startBMP() {
  bmpReady = false;
  const uint8_t addrs[2] = {0x77, 0x76};
  for (uint8_t i = 0; i < 2 && !bmpReady; i++) {
    if (!present(addrs[i])) continue;
    // BMP280 칩 번호는 0x58. 비슷한 BME280(0x60)이 달린 모듈도 받아 줘요
    if (bmp.begin(addrs[i], BMP280_CHIPID) || bmp.begin(addrs[i], 0x60)) { bmpReady = true; bmpAddr = addrs[i]; }
  }
  if (bmpReady) {
    bmp.setSampling(Adafruit_BMP280::MODE_NORMAL, Adafruit_BMP280::SAMPLING_X2,
                    Adafruit_BMP280::SAMPLING_X16, Adafruit_BMP280::FILTER_X16,
                    Adafruit_BMP280::STANDBY_MS_63);
  }
}

void startAll() {
  scanI2C();
  startAHT();
  startBMP();
  Serial.print("AHT20 : "); Serial.println(ahtReady ? "응답함 (주소 0x38)" : "응답 없음");
  Serial.print("BMP280: ");
  if (bmpReady) { Serial.print("응답함 (주소 0x"); Serial.print(bmpAddr, HEX); Serial.println(")"); }
  else Serial.println("응답 없음");
  basePress = NAN;
  humMin = 999; humMax = -999;
  ledStep = 0; ledNext = 0;
}

// ---------------------------------------------------------------- 1초마다 읽기
void readSensors() {
  // 실패한 센서는 1초마다 다시 시작해 봐요 (선을 고쳐 꽂으면 바로 알아채요)
  if (!ahtReady) startAHT();
  if (!bmpReady) startBMP();

  if (ahtReady) {
    sensors_event_t hum, temp;
    if (aht.getEvent(&hum, &temp)) {
      ahtTemp = temp.temperature;
      ahtHum = hum.relative_humidity;
      ahtResult = (ahtTemp < -20 || ahtTemp > 60 || ahtHum < 0 || ahtHum > 100) ? BAD_VALUE : OK;
      if (ahtResult == OK) { humMin = min(humMin, ahtHum); humMax = max(humMax, ahtHum); }
    } else {
      ahtReady = false;
    }
  }
  if (!ahtReady) { ahtResult = NOT_FOUND; ahtTemp = ahtHum = NAN; }

  if (bmpReady && !present(bmpAddr)) bmpReady = false;   // 선이 빠졌어요
  if (bmpReady) {
    bmpTemp = bmp.readTemperature();
    bmpPress = bmp.readPressure() / 100.0f;
    bool bad = isnan(bmpPress) || bmpPress < 800 || bmpPress > 1100 || bmpTemp < -20 || bmpTemp > 60;
    bmpResult = bad ? BAD_VALUE : OK;
    if (bmpResult == OK && isnan(basePress)) basePress = bmpPress;
  } else {
    bmpResult = NOT_FOUND; bmpTemp = bmpPress = NAN;
  }
}

const char* mark(Result r) { return r == OK ? "[정상]" : r == BAD_VALUE ? "[주의]" : "[실패]"; }

unsigned long startTime = 0;

void printStatus() {
  Serial.print("["); Serial.print((millis() - startTime) / 1000); Serial.print("초] ");

  Serial.print("AHT20 "); Serial.print(mark(ahtResult));
  if (ahtResult == NOT_FOUND) Serial.print(" 응답 없음");
  else { Serial.print(" 온도 "); Serial.print(ahtTemp, 1); Serial.print(" C  습도 "); Serial.print(ahtHum, 0); Serial.print(" %"); }

  Serial.print("  |  BMP280 "); Serial.print(mark(bmpResult));
  if (bmpResult == NOT_FOUND) Serial.print(" 응답 없음");
  else {
    Serial.print(" 기압 "); Serial.print(bmpPress, 2); Serial.print(" hPa  온도 "); Serial.print(bmpTemp, 1); Serial.print(" C");
    if (!isnan(basePress)) {
      // 기압 차이로 높이 계산 (땅 가까이에서는 1 hPa ≈ 8.3 m)
      float alt = 44330.0f * (1.0f - pow(bmpPress / basePress, 0.1903f));
      Serial.print("  고도 "); if (alt >= 0) Serial.print('+'); Serial.print(alt, 1); Serial.print(" m");
    }
  }
  Serial.println();

  // 이상할 때만 한 줄 더 알려 줘요
  unsigned long sec = (millis() - startTime) / 1000;
  if (ahtResult == NOT_FOUND && bmpResult == NOT_FOUND && sec % 10 == 5)
    Serial.println("        ↳ 둘 다 응답 없음: 빨강 VDD·검정 GND 선, IIC 단자, 핀 순서 VDD·SDA·GND·SCL 을 확인하세요");
  else if ((ahtResult == NOT_FOUND) != (bmpResult == NOT_FOUND) && sec % 10 == 5)
    Serial.println("        ↳ 하나만 응답 없음: 같은 모듈이라 배선은 맞아요. 선을 다시 꽂아 보고, 그래도 안 되면 모듈 불량이에요");
  if (ahtResult == BAD_VALUE) Serial.println("        ↳ AHT20 값이 범위를 벗어났어요 (온도 -20~60 C, 습도 0~100 %). 선이 헐겁지 않은지 확인");
  if (bmpResult == BAD_VALUE) Serial.println("        ↳ BMP280 기압이 이상해요 (정상 800~1100 hPa). 선을 다시 꽂고 s 를 보내 보세요");
  if (ahtResult == OK && bmpResult == OK && fabs(ahtTemp - bmpTemp) > 5)
    Serial.println("        ↳ 두 온도가 5도 넘게 달라요. 한쪽이 햇빛이나 보드 열을 받고 있지 않은지 확인");
}

void printHelp() {
  Serial.println();
  Serial.println("========== 캔위성 온습도·기압 센서 점검 (AHT20 + BMP280) ==========");
  Serial.println("직접 해 보기: 입김 \"호~\" → 습도 올라감,  머리 위로 들기 → 고도 +1~2 m");
  Serial.println("보낼 글자: z = 지금 높이를 0 m 로,  s = 처음부터 다시 검사,  h = 도움말");
}

// ---------------------------------------------------------------- 시작
void setup() {
  Serial.begin(115200);
  unsigned long t0 = millis();
  while (!Serial && millis() - t0 < 3000) {}   // 시리얼 모니터를 기다림 (최대 3초)

  printHelp();

  matrix.begin();
  memset(frame, 1, sizeof(frame));             // LED 점검: 1초 동안 모두 켜짐
  matrix.renderBitmap(frame, 8, 12);

  Wire.begin();
  Wire.setTimeout(50);
  delay(1000);

  startAll();
  startTime = millis();
}

unsigned long lastRead = 0;
bool breathAnnounced = false, bothAnnounced = false;

void loop() {
  if (millis() - lastRead >= 1000) {
    lastRead = millis();
    readSensors();
    printStatus();

    if (!bothAnnounced && ahtResult == OK && bmpResult == OK) {
      bothAnnounced = true;
      Serial.println(">>> 두 센서 모두 정상이에요! 입김을 불어 습도가 바뀌는지도 확인해 보세요 <<<");
    }
    if (!breathAnnounced && humMax - humMin >= 5) {
      breathAnnounced = true;
      Serial.println(">>> 습도가 움직였어요! AHT20 이 공기를 잘 느끼고 있어요 <<<");
    }
  }

  ledTick();

  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'z' || c == 'Z') {
      basePress = bmpResult == OK ? bmpPress : NAN;
      Serial.println("\n--- 지금 높이를 0 m 로 정했어요 ---");
    } else if (c == 's' || c == 'S') {
      breathAnnounced = bothAnnounced = false;
      printHelp();
      startAll();
      startTime = millis();
    } else if (c == 'h' || c == 'H') {
      printHelp();
    }
  }
}
