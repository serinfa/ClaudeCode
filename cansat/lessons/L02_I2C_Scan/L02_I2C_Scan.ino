// ============================================================================
//  2차시. 센서 찾기 — I2C 통신과 주소
//
//  배울 것
//    - I2C: 선 2개(SDA, SCL)에 센서 여러 개를 함께 연결하는 통신 방법
//    - 센서마다 "주소"(집 주소 같은 번호)가 있어서 서로 구별된다
//    - 연결이 잘 됐는지 확인하는 방법
//
//  연결 (쉴드의 IIC 단자에 꽂기)
//    AHT20+BMP280 모듈, MPU6050, 카메라의 SDA/SCL/VCC/GND
//    ★ 보라색 AHT20+BMP280 모듈은 핀 순서가 VDD·SDA·GND·SCL 로 쉴드(SDA·SCL·5v·G)와 다릅니다.
//      4핀 선을 순서대로 그대로 꽂지 말고, 글자를 보고 한 가닥씩 맞춰 꽂으세요.
//
//  예상 결과
//    0x30 = 카메라   0x38 = AHT20(온습도)   0x68 = MPU6050(자이로)   0x76/0x77 = BMP280(기압)
//
//  하나도 안 보이면 이 예제가 원인을 알려 줍니다.
//    - SDA/SCL 선의 전기 상태 (선이 바뀌었거나 전원이 안 들어갔는지)
//    - 보드 옆면의 흰색 Qwiic 단자(Wire1)에 꽂혀 있는지
// ============================================================================
#include <Wire.h>

#ifndef PIN_WIRE_SDA
#define PIN_WIRE_SDA A4
#endif
#ifndef PIN_WIRE_SCL
#define PIN_WIRE_SCL A5
#endif

int sdaLevel = -1;   // 시작할 때 잰 SDA 선 상태 (1 = 정상)
int sclLevel = -1;   // 시작할 때 잰 SCL 선 상태 (1 = 정상)

// 주소를 보고 어떤 센서인지 이름 알려 주기
const char* sensorName(int address) {
  if (address == 0x30) return "카메라 (OV2640)";
  if (address == 0x38) return "온습도 센서 (AHT20)";
  if (address == 0x68 || address == 0x69) return "자이로 센서 (MPU6050)";
  if (address == 0x76 || address == 0x77) return "기압 센서 (BMP280)";
  return "모르는 장치";
}

// 한 I2C 길(bus)에서 주소 1~126번을 차례로 불러 봅니다.
int scanBus(TwoWire& bus, const char* busName) {
  int found = 0;
  for (int address = 1; address < 127; address++) {
    bus.beginTransmission(address);
    int answer = bus.endTransmission();   // 0 이면 대답이 있음!
    if (answer == 0) {
      found++;
      Serial.print("찾았다! ");
      Serial.print(busName);
      Serial.print(" 주소 0x");
      if (address < 16) Serial.print("0");
      Serial.print(address, HEX);
      Serial.print("  → ");
      Serial.println(sensorName(address));
    }
  }
  return found;
}

void setup() {
  Serial.begin(115200);

  // I2C를 켜기 전에 SDA, SCL 선의 상태를 잽니다.
  // 센서 모듈에 전원이 들어가 있으면 두 선 모두 1(HIGH)이어야 정상이에요.
  pinMode(PIN_WIRE_SDA, INPUT);
  pinMode(PIN_WIRE_SCL, INPUT);
  delay(500);              // 센서가 깨어날 시간
  sdaLevel = digitalRead(PIN_WIRE_SDA);
  sclLevel = digitalRead(PIN_WIRE_SCL);

  Wire.begin();            // 쉴드 IIC 단자 (보드의 SDA/SCL 핀)
  Wire1.begin();           // 보드 옆면 흰색 Qwiic 단자
  delay(1500);             // 시리얼 모니터가 열릴 시간
}

void loop() {
  Serial.println("---- I2C 센서 찾는 중 ----");
  Serial.print("선 상태: SDA=");
  Serial.print(sdaLevel);
  Serial.print("  SCL=");
  Serial.print(sclLevel);
  Serial.println(sdaLevel == 1 && sclLevel == 1 ? "  (정상)" : "  (이상! 아래 안내를 보세요)");

  int found = scanBus(Wire, "[쉴드 IIC]");
  int foundQwiic = scanBus(Wire1, "[Qwiic]");

  Serial.print("모두 ");
  Serial.print(found);
  Serial.println("개 발견");

  if (foundQwiic > 0) {
    Serial.println("※ 옆면 흰색 Qwiic 단자에 꽂혀 있어요. 쉴드의 IIC 단자로 옮겨 꽂으세요.");
  }
  if (found == 0) {
    Serial.println("하나도 못 찾았어요. 차례로 확인하세요:");
    if (sdaLevel == 0 || sclLevel == 0) {
      Serial.println(" 1) SDA나 SCL이 0이에요 → 센서 전원(VCC·GND)이 빠졌거나,");
      Serial.println("    SDA/SCL 선이 VCC·GND 자리에 꽂혔어요. 선 색과 글자를 다시 맞추세요.");
      Serial.println("    ★ 보라색 온습도·기압 모듈은 핀 순서가 VDD·SDA·GND·SCL 이라");
      Serial.println("      쉴드(SDA·SCL·5v·G)와 달라요. 4핀 선을 그대로 꽂으면 모든 센서가 멈춰요.");
      Serial.println("      모듈 글자를 보고 VDD→5v, GND→G, SDA→SDA, SCL→SCL 한 가닥씩 꽂으세요.");
    } else {
      Serial.println(" 1) SDA와 SCL을 서로 바꿔 꽂았는지 (가장 흔한 실수)");
    }
    Serial.println(" 2) 쉴드가 보드에 끝까지 눌려 꽂혔는지 (핀이 떠 있으면 안 돼요)");
    Serial.println(" 3) 센서 모듈의 VCC→5v, GND→G 가 맞는지");
    Serial.println(" 4) 센서를 하나만 꽂고 다시 해 보기 → 범인 찾기");
  }
  Serial.println();

  // 👉 도전: 센서 선을 하나 빼면 어떻게 되나요? 다시 꽂으면?
  delay(3000);
}
