// ============================================================================
//  캔위성 GPS 단독 점검 (GpsOnly) — NEO-7M
//
//  GPS 하나만 확인하는 가장 간단한 예제예요. Wi-Fi 를 쓰지 않고, 탭도 이 파일 하나뿐이에요.
//  센서·카메라를 빼고 GPS 만 꽂아도 됩니다.
//
//  연결: GPS TX → 보드 D0(RX),  VCC → 5V,  GND → GND   (GPS RX 는 비워 둬도 돼요)
//        쉴드를 쓰면 노랑 상자(UART) 단자에 꽂아요. 바로 아래 주황(CAN) 단자가 아니에요!
//
//  사용법
//    1) 이 폴더(GpsOnly)째 Arduino IDE 로 열어 업로드 (라이브러리: TinyGPSPlus)
//    2) 시리얼 모니터 115200 을 열고, 하늘이 보이는 곳(창가, 야외)에 두기
//    3) 1초마다 상태가 나와요.  r = GPS 원래 문장 보기/숨기기,  s = 처음부터 다시
//
//  GPS 속도(baud)를 자동으로 찾아요: 9600 에서 글자가 깨지면 4800, 38400, 57600, 115200 순서로 바꿔 봐요.
//
//  LED 매트릭스 (USB 없이 배터리만 꽂아도 볼 수 있어요)
//    켜면 1초 모두 켜짐(LED 점검) → 아래 상태
//    [✗ 깜빡임]        GPS 글자가 안 들어옴 → 배선(TX→D0), 전원 확인
//    [✗ 계속]          글자는 오는데 깨짐 → 속도를 바꿔 가며 찾는 중
//    [숫자 + 도는 점]  연결은 정상, 위치 찾는 중 (숫자 = 보이는 위성 수)
//    [✓] ↔ [숫자]      위치 잡음! 정상 (숫자 = 위치 계산에 쓴 위성 수)
// ============================================================================
#include <Arduino_LED_Matrix.h>
#include <TinyGPSPlus.h>

const long BAUDS[] = {9600, 4800, 38400, 57600, 115200};   // 9600 이 NEO-7M 기본값
const int BAUD_COUNT = sizeof(BAUDS) / sizeof(BAUDS[0]);
int baudIdx = 0;

ArduinoLEDMatrix matrix;
TinyGPSPlus gps;
TinyGPSCustom gsvGP(gps, "GPGSV", 3);   // 하늘에 보이는 GPS 위성 수 (위치를 못 잡아도 나와요)
TinyGPSCustom gsvGN(gps, "GNGSV", 3);
bool showRaw = false;

enum GpsState { NO_DATA, BAD_DATA, SEARCHING, FIXED };
GpsState state = NO_DATA;
unsigned long lastCharTime = 0;     // 마지막으로 글자가 들어온 시각
unsigned long firstFixTime = 0;     // 처음 위치를 잡은 시각 (0 = 아직)
unsigned long startTime = 0;        // 검사를 시작한 시각 (s 를 보내면 다시)

// ---------------------------------------------------------------- LED 매트릭스
const uint8_t ICON_OK[8] = {   // ✓
  0b00000000, 0b00000001, 0b00000011, 0b10000110, 0b11001100, 0b01111000, 0b00110000, 0b00000000};
const uint8_t ICON_NG[8] = {   // ✗
  0b10000001, 0b11000011, 0b01100110, 0b00111100, 0b00111100, 0b01100110, 0b11000011, 0b10000001};
const uint8_t DIGIT[10][5] = {
  {7, 5, 5, 5, 7}, {2, 6, 2, 2, 7}, {7, 1, 7, 4, 7}, {7, 1, 3, 1, 7}, {5, 5, 7, 1, 1},
  {7, 4, 7, 1, 7}, {7, 4, 7, 5, 7}, {7, 1, 1, 2, 2}, {7, 5, 7, 5, 7}, {7, 5, 7, 1, 7}};
// 도는 점: 3x3 고리 둘레 8칸 (행, 열)
const uint8_t SPIN[8][2] = {{2, 9}, {2, 10}, {2, 11}, {3, 11}, {4, 11}, {4, 10}, {4, 9}, {3, 9}};

uint8_t frame[8][12];

void drawIcon(const uint8_t icon[8], int col) {
  for (int r = 0; r < 8; r++)
    for (int c = 0; c < 8; c++)
      if (icon[r] & (0x80 >> c)) frame[r][col + c] = 1;
}

void drawDigit(int d, int col) {
  for (int r = 0; r < 5; r++)
    for (int c = 0; c < 3; c++)
      if (DIGIT[d][r] & (4 >> c)) frame[r + 1][col + c] = 1;
}

// 0~99 를 두 자리로 (한 자리면 한 글자만)
void drawNumber(int n, int col) {
  if (n > 99) n = 99;
  if (n >= 10) { drawDigit(n / 10, col); drawDigit(n % 10, col + 4); }
  else drawDigit(n, col + 2);
}

int satellites() { return gps.satellites.isValid() ? (int)gps.satellites.value() : 0; }

// 하늘에 보이는 위성 수 (GSV 문장). 위치를 잡기 전에도 0 보다 크면 안테나가 신호를 받고 있는 거예요.
int inView() {
  if (gsvGP.isValid() && gsvGP.age() < 5000) return atoi(gsvGP.value());
  if (gsvGN.isValid() && gsvGN.age() < 5000) return atoi(gsvGN.value());
  return 0;
}

unsigned long ledNext = 0;
int ledStep = 0;
void ledTick() {
  if (millis() < ledNext) return;
  memset(frame, 0, sizeof(frame));
  switch (state) {
    case NO_DATA:                         // ✗ 깜빡임
      if (ledStep % 2 == 0) drawIcon(ICON_NG, 2);
      ledNext = millis() + 500;
      break;
    case BAD_DATA:                        // ✗ 계속
      drawIcon(ICON_NG, 2);
      ledNext = millis() + 500;
      break;
    case SEARCHING:                       // 보이는 위성 수 + 도는 점
      drawNumber(inView(), 0);
      frame[SPIN[ledStep % 8][0]][SPIN[ledStep % 8][1]] = 1;
      ledNext = millis() + 150;
      break;
    case FIXED:                           // ✓ (1.5초) ↔ 위성 수 (1초)
      if (ledStep % 2 == 0) { drawIcon(ICON_OK, 2); ledNext = millis() + 1500; }
      else { drawNumber(satellites(), 2); ledNext = millis() + 1000; }
      break;
  }
  matrix.renderBitmap(frame, 8, 12);
  ledStep++;
}

// ---------------------------------------------------------------- 상태 판단
uint32_t lastPassed = 0;
unsigned long lastGoodTime = 0;     // 마지막으로 올바른 문장이 들어온 시각
unsigned long baudSince = 0;        // 지금 속도로 듣기 시작한 시각
bool baudFound = false;

void setBaud(int idx) {
  baudIdx = idx % BAUD_COUNT;
  Serial1.end();
  Serial1.begin(BAUDS[baudIdx]);
  baudSince = millis();
  lastGoodTime = 0;
}

void updateState() {
  if (gps.passedChecksum() != lastPassed) { lastPassed = gps.passedChecksum(); lastGoodTime = millis(); }
  GpsState before = state;
  if (lastCharTime == 0 || millis() - lastCharTime > 2000) state = NO_DATA;
  else if (lastGoodTime == 0 || millis() - lastGoodTime > 3000) state = BAD_DATA;
  else if (gps.location.isValid() && gps.location.age() < 3000) state = FIXED;
  else state = SEARCHING;

  // 글자가 깨져서 오면 4초마다 다른 속도로 바꿔 봐요
  if (state == BAD_DATA && millis() - baudSince > 4000) {
    setBaud(baudIdx + 1);
    Serial.print("... 글자가 깨져서 GPS 속도를 ");
    Serial.print(BAUDS[baudIdx]);
    Serial.println(" 으로 바꿔서 다시 들어 봐요");
    if (baudIdx == 0) Serial.println("    속도를 모두 바꿔 봐도 깨져요. GND 선이 헐겁거나, GPS 가 아닌 다른 단자(CAN)에 꽂혔는지 확인하세요.");
  }
  // 올바른 문장이 처음 들어오면 속도를 알려 줘요
  if (!baudFound && lastGoodTime != 0) {
    baudFound = true;
    Serial.print(">>> GPS 와 대화 성공! 속도 ");
    Serial.print(BAUDS[baudIdx]);
    if (BAUDS[baudIdx] == 9600) Serial.println(" (정상) <<<");
    else {
      Serial.println(" <<<");
      Serial.print("    이 GPS 는 9600 이 아니에요. 완성 코드 config.h 의 GPS_BAUD 를 ");
      Serial.print(BAUDS[baudIdx]);
      Serial.println(" 으로 바꾸세요.");
    }
  }

  if (state == FIXED && firstFixTime == 0) firstFixTime = millis();
  if (state != before) { ledStep = 0; ledNext = 0; }
}

// ---------------------------------------------------------------- 1초마다 알림
void printTime2(int v) { if (v < 10) Serial.print('0'); Serial.print(v); }

void printStatus() {
  unsigned long sec = (millis() - startTime) / 1000;
  Serial.print("["); Serial.print(sec); Serial.print("초] ");
  switch (state) {
    case NO_DATA:
      Serial.println("[실패] GPS 글자가 안 들어와요. GPS TX → D0(노랑 UART 단자 RX), VCC → 5V, GND 확인");
      if (sec >= 5 && sec % 10 == 5) {
        Serial.println("        · GPS 의 작은 LED 가 켜져 있나요? 꺼져 있으면 전원(VCC, GND) 문제예요.");
        Serial.println("        · TX 와 RX 를 바꿔 꽂지 않았나요? GPS TX 가 보드 RX(D0) 로 가야 해요.");
      }
      return;
    case BAD_DATA:
      Serial.print("[확인 중] 글자는 오는데 깨져 있어요 (속도 ");
      Serial.print(BAUDS[baudIdx]);
      Serial.print(", 틀린 문장 ");
      Serial.print(gps.failedChecksum());
      Serial.println("개). 다른 속도로 바꿔 보는 중...");
      return;
    case SEARCHING:
      Serial.print("[연결 정상] 위치 찾는 중... 보이는 위성 ");
      Serial.print(inView());
      Serial.print("개, 계산에 쓴 위성 ");
      Serial.print(satellites());
      Serial.print("개");
      if (inView() == 0 && sec > 60) Serial.print("  ← 위성이 하나도 안 보여요. 안테나(네모 면)가 하늘을 보게, 창가나 밖으로!");
      else Serial.print("  (하늘이 보이는 곳에서 1~5분 기다리기)");
      Serial.println();
      return;
    case FIXED:
      break;
  }
  Serial.print("[정상] 위성 "); Serial.print(satellites());
  Serial.print("개  위도 "); Serial.print(gps.location.lat(), 6);
  Serial.print("  경도 "); Serial.print(gps.location.lng(), 6);
  if (gps.altitude.isValid()) { Serial.print("  높이 "); Serial.print(gps.altitude.meters(), 1); Serial.print("m"); }
  if (gps.speed.isValid()) { Serial.print("  속도 "); Serial.print(gps.speed.kmph(), 1); Serial.print("km/h"); }
  if (gps.hdop.isValid()) {
    Serial.print("  정확도(HDOP) "); Serial.print(gps.hdop.hdop(), 1);
    Serial.print(gps.hdop.hdop() < 2 ? " 좋음" : gps.hdop.hdop() < 5 ? " 보통" : " 나쁨");
  }
  if (gps.time.isValid()) {
    Serial.print("  한국 시각 ");
    printTime2((gps.time.hour() + 9) % 24); Serial.print(':');   // 한국 시간 = 세계 표준시 + 9
    printTime2(gps.time.minute()); Serial.print(':');
    printTime2(gps.time.second());
  }
  Serial.println();
}

void printHelp() {
  Serial.println();
  Serial.println("========== 캔위성 GPS 단독 점검 ==========");
  Serial.println("하늘이 보이는 곳에 두세요. 처음 위치를 잡는 데 1~5분 걸려요.");
  Serial.println("r = GPS 원래 문장 보기/숨기기,  s = 처음부터 다시");
}

// ---------------------------------------------------------------- 시작
void setup() {
  Serial.begin(115200);
  unsigned long t0 = millis();
  while (!Serial && millis() - t0 < 3000) {}   // 시리얼 모니터를 기다림 (최대 3초)

  matrix.begin();
  memset(frame, 1, sizeof(frame));             // LED 점검: 1초 동안 모두 켜짐
  matrix.renderBitmap(frame, 8, 12);
  setBaud(0);
  delay(1000);

  printHelp();
  startTime = millis();
}

unsigned long lastPrint = 0;
bool fixAnnounced = false;

void loop() {
  while (Serial1.available()) {
    char c = Serial1.read();
    lastCharTime = millis();
    if (showRaw) Serial.write(c);
    gps.encode(c);
  }

  updateState();
  ledTick();

  if (state == FIXED && !fixAnnounced) {
    fixAnnounced = true;
    Serial.print(">>> 위치를 잡았어요! 시작하고 ");
    Serial.print((firstFixTime - startTime) / 1000);
    Serial.println("초 걸렸어요 <<<");
    Serial.print("    지도에서 보기 (인터넷 필요): https://maps.google.com/?q=");
    Serial.print(gps.location.lat(), 6); Serial.print(','); Serial.println(gps.location.lng(), 6);
  }

  if (!showRaw && millis() - lastPrint >= 1000) {
    lastPrint = millis();
    printStatus();
  }

  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'r' || c == 'R') {
      showRaw = !showRaw;
      Serial.println(showRaw ? "\n--- GPS 원래 문장 보기 (r 을 다시 보내면 숨김) ---" : "\n--- 원래 문장 숨김 ---");
    } else if (c == 's' || c == 'S') {
      firstFixTime = 0; fixAnnounced = false; baudFound = false; lastCharTime = 0;
      setBaud(0);
      printHelp();
      startTime = millis();
    }
  }
}
