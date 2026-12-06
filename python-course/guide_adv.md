# 교대생을 위한 파이썬 심화 — 강의계획서 · 예제 · 문제 해설

- 과정: 16차시 × 3시간 · 『기초 정수론과 파이썬』 제1부 심화
- 대상: 기초과정 이수자 또는 파이썬 입문 경험이 있는 교대생
- 교재: 『기초 정수론과 파이썬』(최근배·최은선·박남제, 홍릉) **제1부 파이썬 코딩 기초** (1장 설치, 2장 자료형, 3장 조건문, 4장 반복문, 5장 함수)
- 실습 환경: 구글 코랩 (VS Code·아나콘다도 가능)

## 차시별 시간 운영

| 단계 | 시간 |
|---|---|
| 복습 퀴즈·도입 | 15분 |
| 개념 심화 | 40분 |
| 예제 실습 | 45분 |
| 휴식 | 10분 |
| 문제 해결·탐구 | 50분 |
| 교실 적용 토의·정리 | 20분 |

## 과정 개요

| 차시 | 주제 | 교재 연계 | 예제 | 문제 |
|---|---|---|---|---|
| 01 | 개발 환경 비교와 출력 심화 | 1부 1장 파이썬 설치 (VS Code · 코랩 · 아나콘다), 2장 도입 | 4 | 6 |
| 02 | 문자열 심화: 메서드와 처리 | 1부 2장 01 문자 (pp.33–37) 심화 | 4 | 6 |
| 03 | 숫자 심화: 연산, 진법, 실수 오차 | 1부 2장 02 숫자 (pp.38–42) 심화 | 4 | 6 |
| 04 | 변수 심화: 자료형, 참조, 입력 처리 | 1부 2장 03 변수 (pp.43–44) 심화 | 4 | 6 |
| 05 | 리스트 심화: 2차원 리스트와 컴프리헨션 | 1부 2장 04 리스트 (pp.45–47) 심화 | 4 | 6 |
| 06 | 딕셔너리·집합·불리언 심화 | 1부 2장 05 딕셔너리, 06 불리언 (pp.48–53) 심화 | 4 | 6 |
| 07 | 조건문 심화: 판단 설계와 테스트 | 1부 3장 조건문 (pp.54–71) 심화 | 4 | 6 |
| 08 | 조건문 응용과 예외 처리 | 1부 3장 03–04 + 입력 검증 확장 | 4 | 6 |
| 09 | for 반복문 심화: 순회 도구와 누적 패턴 | 1부 4장 01 for 반복문 (pp.74–82) 심화 | 4 | 6 |
| 10 | while 반복문 심화: 조건 반복과 시뮬레이션 | 1부 4장 02 while 반복문 (pp.83–86) 심화 | 4 | 6 |
| 11 | break · continue와 기초 알고리즘 | 1부 4장 03 break, continue (pp.87–90) 심화 | 4 | 6 |
| 12 | 내장 함수 심화와 모듈 활용 | 1부 5장 01 내장 함수 (pp.93–101) 심화 | 4 | 6 |
| 13 | 사용자 정의 함수 심화: 설계와 분해 | 1부 5장 02 사용자 정의 함수 (pp.102–105) 심화 | 4 | 6 |
| 14 | 변수의 범위와 재귀 함수 | 1부 5장 03 전역 변수, 지역 변수 (pp.106–110) 심화 | 4 | 6 |
| 15 | 종합 프로젝트 I: 교실 업무 자동화 | 1부 2–5장 종합 | 4 | 6 |
| 16 | 종합 프로젝트 II: 초등 학습용 프로그램 발표 | 1부 전체 종합 | 4 | 4 |

## 평가 (예시)

| 항목 | 비율 |
|---|---|
| 출석·수업 참여(손코딩 노트) | 20% |
| 차시 과제 | 30% |
| 중간 프로젝트 | 20% |
| 최종 프로젝트(발표·지도안) | 30% |

---

## 01차시. 개발 환경 비교와 출력 심화

교재: 1부 1장 파이썬 설치 (VS Code · 코랩 · 아나콘다), 2장 도입

**학습 목표**

1. VS Code·코랩·아나콘다(주피터)의 장단점을 비교하고 수업 환경을 고른다
2. 파이썬 코드가 실행되는 과정(인터프리터)과 에러의 종류를 이해한다
3. print()의 sep·end와 f-문자열 서식으로 보기 좋은 출력을 만든다

### 개념

**세 가지 개발 환경 (교재 1장)**

- VS Code: 설치형 편집기, 파일 단위 프로젝트에 적합
- 구글 코랩: 설치 없이 브라우저에서, 공유 쉬움 (런타임 12시간 제한)
- 아나콘다 + 주피터: 과학 계산 패키지 포함, 오프라인 사용
- 초등 교실 → 계정·설치 부담이 적은 환경을 고르는 것이 핵심

**실행 원리와 에러의 종류**

- 파이썬은 한 줄씩 해석해 실행하는 인터프리터 언어
- SyntaxError: 문법 오류 → 실행 전에 발견
- NameError, TypeError, ZeroDivisionError: 실행 중 오류
- 에러 메시지의 마지막 줄 + 줄 번호를 먼저 읽는다

**f-문자열 서식**

- f'{값:>8}' 오른쪽 정렬, {값:<8} 왼쪽, {값:^8} 가운데
- f'{값:.2f}' 소수 둘째 자리, f'{값:,}' 천 단위 쉼표
- f'{값:05d}' 0으로 채운 다섯 자리
- 표 형태 출력은 폭을 고정하면 깔끔해진다

### 예제

**예제 1. sep와 end 활용** — 한 줄에 이어 출력하기

```python
print('2026', '12', '06', sep='.')
for i in range(1, 6):
    print(i, end=' ')
print()
print('A', 'B', 'C', sep=' → ', end='!\n')
```

실행 결과:

```text
2026.12.06
1 2 3 4 5 
A → B → C!
```

**예제 2. 영수증 출력** — 폭을 고정한 표 서식

```python
items = [('연필', 500, 12), ('공책', 1200, 5), ('지우개', 800, 3)]
print(f"{'품목':<6}{'단가':>8}{'수량':>6}{'금액':>10}")
for name, p, q in items:
    print(f'{name:<6}{p:>8,}{q:>6}{p * q:>10,}')
```

실행 결과:

```text
품목          단가    수량        금액
연필         500    12     6,000
공책       1,200     5     6,000
지우개        800     3     2,400
```

**예제 3. 에러 세 가지 읽기** — TypeError: 문자와 숫자를 더할 수 없다

```python
age = 12
print('나이: ' + age)
```

실행 결과:

```text
TypeError: can only concatenate str (not "int") to str
```

**예제 4. 여러 줄 문자열** — ''' 세 개로 감싸 안내문 출력

```python
notice = '''[가정통신문]
다음 주 월요일은 현장체험학습입니다.
준비물: 도시락, 물'''
print(notice)
```

실행 결과:

```text
[가정통신문]
다음 주 월요일은 현장체험학습입니다.
준비물: 도시락, 물
```

### 문제와 해설

**문제 1.** 학습 목표 세 줄을 print() 한 번과 '\n'(줄바꿈)만으로 출력하라.

예시 답안:

```python
print('1. 변수를 안다\n2. 반복문을 쓴다\n3. 함수를 만든다')
```

실행 결과:

```text
1. 변수를 안다
2. 반복문을 쓴다
3. 함수를 만든다
```

**문제 2.** for와 end를 이용해 1부터 10까지 ‘1, 2, …, 10’처럼 쉼표로 구분해 한 줄에 출력하라. (마지막 쉼표 없음)

예시 답안:

```python
for i in range(1, 11):
    if i < 10:
        print(i, end=', ')
    else:
        print(i)
# 또는 print(*range(1, 11), sep=', ')
```

실행 결과:

```text
1, 2, 3, 4, 5, 6, 7, 8, 9, 10
```

**문제 3.** 원주율 3.141592653을 소수 첫째·셋째·다섯째 자리까지 각각 f-문자열로 출력하라.

예시 답안:

```python
pi = 3.141592653
print(f'{pi:.1f}')
print(f'{pi:.3f}')
print(f'{pi:.5f}')
```

실행 결과:

```text
3.1
3.142
3.14159
```

**문제 4.** 출석번호 1~5를 001, 002, …, 005 형식으로 출력하라.

예시 답안:

```python
for n in range(1, 6):
    print(f'{n:03d}')
```

실행 결과:

```text
001
002
003
004
005
```

**문제 5.** 다음 코드의 에러 종류를 예측하고 고쳐라: print("총 " + 3 + "명")

예시 답안:

```python
# TypeError: str과 int는 + 로 연결할 수 없다
print('총 ' + str(3) + '명')
print(f'총 {3}명')
```

실행 결과:

```text
총 3명
총 3명
```

**문제 6.** 급식 메뉴 3개와 칼로리를 폭을 맞춘 표로 출력하라. (밥 300, 김치찌개 250, 계란말이 180)

예시 답안:

```python
menu = [('밥', 300), ('김치찌개', 250), ('계란말이', 180)]
for name, kcal in menu:
    print(f'{name:<6}{kcal:>5} kcal')
print(f"{'합계':<6}{sum(k for _, k in menu):>5} kcal")
```

실행 결과:

```text
밥       300 kcal
김치찌개    250 kcal
계란말이    180 kcal
합계      730 kcal
```

### 교실로 연결하기

- 초등 수업 연계: 학교 현장에서는 기기·계정 여건이 다양하다. 환경 비교표를 직접 작성하고, ‘에러 메시지 읽기’를 학생이 스스로 디버깅하는 습관 지도와 연결하자.
- 과제: 세 개발 환경 비교표(설치·비용·공유·오프라인·초등 적합성) 작성 + 영수증 출력 프로그램 확장.

---

## 02차시. 문자열 심화: 메서드와 처리

교재: 1부 2장 01 문자 (pp.33–37) 심화

**학습 목표**

1. 문자열 메서드(upper, replace, split, join, find, count, strip)를 사용한다
2. 문자열은 바꿀 수 없는(immutable) 자료형임을 이해한다
3. ord()·chr()로 문자와 코드값의 관계를 탐구한다

### 개념

**자주 쓰는 문자열 메서드**

- s.upper() / s.lower() : 대·소문자 변환
- s.replace(a, b) : 바꾸기 · s.count(a) : 개수 · s.find(a) : 위치
- s.split(구분자) → 리스트 / '구분자'.join(리스트) → 문자열
- s.strip() : 앞뒤 공백 제거 (입력 정리에 필수)

**문자열은 바꿀 수 없다**

- s[0] = 'J' → TypeError
- 메서드는 원본을 바꾸지 않고 새 문자열을 돌려준다
- 바꾸려면 새 값을 다시 대입: s = s.replace(…)
- 리스트(가변)와 비교해 이해하기

**문자와 코드값**

- 컴퓨터는 문자를 숫자(유니코드)로 저장한다
- ord('A') → 65, chr(65) → 'A'
- '가'는 44032, 한글 11172자가 차례로 배치
- 문자열 비교(‘수학’ < ‘수확’)가 가능한 이유

### 예제

**예제 1. 문장 분석기** — 단어 수, 글자 수(공백 제외), 특정 낱말 개수

```python
text = '나는 파이썬이 좋다 파이썬은 쉽고 파이썬은 재밌다'
words = text.split()
print('단어 수:', len(words))
print('글자 수:', len(text.replace(' ', '')))
print('파이썬 등장:', text.count('파이썬'))
```

실행 결과:

```text
단어 수: 7
글자 수: 21
파이썬 등장: 3
```

**예제 2. 이메일 아이디 분리** — find와 슬라이싱

```python
email = 'teacher.kim@school.kr'
at = email.find('@')
print('아이디:', email[:at])
print('도메인:', email[at + 1:])
print(email.split('@'))
```

실행 결과:

```text
아이디: teacher.kim
도메인: school.kr
['teacher.kim', 'school.kr']
```

**예제 3. 회문 판별 (공백·대소문자 무시)** — 정리 → 뒤집기 → 비교

```python
s = 'Never odd or even'
clean = s.replace(' ', '').lower()
print(clean)
print(clean == clean[::-1])
```

실행 결과:

```text
neveroddoreven
True
```

**예제 4. 알파벳 한 칸씩 밀기** — ord·chr로 문자 변환 (카이사르 암호의 원리)

```python
word = 'HELLO'
result = ''
for ch in word:
    result += chr((ord(ch) - 65 + 3) % 26 + 65)
print(result)
```

실행 결과:

```text
KHOOR
```

### 문제와 해설

**문제 1.** '  Hello Python World  '의 앞뒤 공백을 없애고 단어 리스트로 나눈 뒤 단어 개수를 출력하라.

예시 답안:

```python
s = '  Hello Python World  '
words = s.strip().split()
print(words, len(words))
```

실행 결과:

```text
['Hello', 'Python', 'World'] 3
```

**문제 2.** 전화번호 '010-1234-5678'에서 '-'를 없앤 문자열과, 가운데 4자리를 '****'로 가린 문자열을 출력하라.

예시 답안:

```python
tel = '010-1234-5678'
print(tel.replace('-', ''))
parts = tel.split('-')
print(parts[0] + '-****-' + parts[2])
```

실행 결과:

```text
01012345678
010-****-5678
```

**문제 3.** 문장 'banana'에서 'a'의 개수와 처음/마지막 위치(find, rfind)를 출력하라.

예시 답안:

```python
s = 'banana'
print(s.count('a'), s.find('a'), s.rfind('a'))
```

실행 결과:

```text
3 1 5
```

**문제 4.** 이름 리스트 ['하늘','바다','별']을 join으로 '하늘, 바다, 별' 형태의 한 문자열로 만들어라.

예시 답안:

```python
names = ['하늘', '바다', '별']
print(', '.join(names))
```

실행 결과:

```text
하늘, 바다, 별
```

**문제 5.** 'A'부터 'Z'까지 chr()와 range()로 한 줄에 출력하라.

예시 답안:

```python
print(''.join(chr(c) for c in range(ord('A'), ord('Z') + 1)))
```

실행 결과:

```text
ABCDEFGHIJKLMNOPQRSTUVWXYZ
```

**문제 6.** 문장의 각 단어 첫 글자만 대문자로 바꿔라: 'i love korean education' (split·upper·join 사용, title() 금지)

예시 답안:

```python
s = 'i love korean education'
print(' '.join(w[0].upper() + w[1:] for w in s.split()))
```

실행 결과:

```text
I Love Korean Education
```

### 교실로 연결하기

- 초등 수업 연계: 국어의 낱말 수 세기·띄어쓰기, 영어의 대소문자 지도와 연결된다. ord/chr는 ‘컴퓨터는 모든 것을 수로 저장한다’는 정보 교육의 핵심 개념(자료의 표현)을 보여 준다.
- 과제: 동시 한 편을 문자열로 넣고 행 수·단어 수·가장 많이 나온 글자를 출력하는 ‘동시 분석기’.

---

## 03차시. 숫자 심화: 연산, 진법, 실수 오차

교재: 1부 2장 02 숫자 (pp.38–42) 심화

**학습 목표**

1. 연산자 우선순위와 //, %, ** 의 성질을 활용한다
2. bin(), hex(), int(문자열, 진법)으로 2진법을 탐구한다
3. 실수 오차의 원인을 이해하고 round·fractions로 대처한다

### 개념

**연산자 우선순위**

- ** → 단항 - → * / // % → + - → 비교 → not → and → or
- -2 ** 2 는 -4 (거듭제곱이 먼저)
- 헷갈리면 괄호를 쓰는 것이 좋은 습관
- 음수 나눗셈: -7 // 2 = -4, -7 % 2 = 1 (내림 기준)

**2진법과 컴퓨터**

- 컴퓨터는 0과 1(2진법)로 수를 저장한다 (교재 2장 02)
- bin(13) → '0b1101', hex(255) → '0xff'
- int('1101', 2) → 13 : n진법 문자열을 10진수로
- 자릿값: 1101₂ = 1×8 + 1×4 + 0×2 + 1×1

**실수 오차 다루기**

- 0.1은 2진법으로 무한소수 → 근삿값으로 저장
- 실수끼리 == 비교 대신 abs(a - b) < 1e-9
- fractions.Fraction: 분수를 정확하게 계산
- 돈 계산은 원 단위 정수로 처리하는 것이 안전

### 예제

**예제 1. 자릿수 분해** — // 와 % 로 각 자리 숫자 꺼내기

```python
n = 4827
print('천:', n // 1000)
print('백:', n // 100 % 10)
print('십:', n // 10 % 10)
print('일:', n % 10)
```

실행 결과:

```text
천: 4
백: 8
십: 2
일: 7
```

**예제 2. 10진수 → 2진수 손계산 재현** — 2로 나눈 나머지를 거꾸로 읽기

```python
n = 13
bits = ''
while n > 0:
    bits = str(n % 2) + bits
    n = n // 2
print(bits, bin(13))
```

실행 결과:

```text
1101 0b1101
```

**예제 3. 분수 계산기** — Fraction은 자동으로 기약분수

```python
from fractions import Fraction as F
print(F(1, 2) + F(1, 3))
print(F(3, 4) - F(1, 6))
print(F(2, 3) * F(9, 10))
print(F(6, 8), float(F(6, 8)))
```

실행 결과:

```text
5/6
7/12
3/5
3/4 0.75
```

**예제 4. 반올림의 함정** — round는 ‘짝수 쪽 반올림’(은행가 반올림)

```python
print(round(2.5), round(3.5), round(0.125, 2))
import math
print(math.floor(2.5 + 0.5), math.ceil(2.1), math.trunc(-2.7))
```

실행 결과:

```text
2 4 0.12
3 3 -2
```

### 문제와 해설

**문제 1.** 세 자리 수 n=739의 각 자리 숫자의 합을 // 와 % 로 구하라.

예시 답안:

```python
n = 739
print(n // 100 + n // 10 % 10 + n % 10)
```

실행 결과:

```text
19
```

**문제 2.** 10을 2진수, 16진수로 바꾸고, 2진수 '101010'을 10진수로 바꿔라.

예시 답안:

```python
print(bin(10), hex(10))
print(int('101010', 2))
```

실행 결과:

```text
0b1010 0xa
42
```

**문제 3.** 0.1을 10번 더한 값이 1.0과 같은지 ==로 확인하고, 오차를 허용하는 비교로 다시 확인하라.

예시 답안:

```python
s = 0
for _ in range(10):
    s += 0.1
print(s, s == 1.0, abs(s - 1.0) < 1e-9)
```

실행 결과:

```text
0.9999999999999999 False True
```

**문제 4.** Fraction으로 1/2 + 1/4 + 1/8 + 1/16 을 계산하고 1에 얼마나 부족한지 구하라.

예시 답안:

```python
from fractions import Fraction as F
s = F(1, 2) + F(1, 4) + F(1, 8) + F(1, 16)
print(s, 1 - s)
```

실행 결과:

```text
15/16 1/16
```

**문제 5.** -17 // 5, -17 % 5 의 결과를 예측하고 5 × 몫 + 나머지 = -17 임을 확인하라.

예시 답안:

```python
q, r = -17 // 5, -17 % 5
print(q, r, 5 * q + r)
```

실행 결과:

```text
-4 3 -17
```

**문제 6.** 2의 거듭제곱 2⁰~2¹⁰을 표로 출력하고, 1KB=2¹⁰바이트임을 확인하라.

예시 답안:

```python
for k in range(11):
    print(f'2^{k:<2} = {2 ** k:>5}')
```

실행 결과:

```text
2^0  =     1
2^1  =     2
2^2  =     4
2^3  =     8
2^4  =    16
2^5  =    32
2^6  =    64
2^7  =   128
2^8  =   256
2^9  =   512
2^10 =  1024
```

### 교실로 연결하기

- 초등 수업 연계: 초등 ‘자릿값’, ‘분수의 덧셈’, ‘어림하기(올림·버림·반올림)’ 단원과 직결된다. round의 은행가 반올림은 ‘교과서 반올림과 컴퓨터 반올림이 왜 다를까?’라는 좋은 탐구 질문이 된다.
- 과제: 자연수를 입력받아 2진수로 바꾸는 과정(나눗셈 표)을 단계별로 출력하는 프로그램.

---

## 04차시. 변수 심화: 자료형, 참조, 입력 처리

교재: 1부 2장 03 변수 (pp.43–44) 심화

**학습 목표**

1. 변수가 값을 가리키는 이름(참조)임을 이해한다
2. 튜플과 다중 할당, 언패킹을 활용한다
3. input().split()과 map()으로 여러 값을 한 번에 입력받는다

### 개념

**변수는 이름표 (참조)**

- a = [1, 2]; b = a → 같은 리스트에 이름이 두 개
- b를 바꾸면 a도 바뀐다 (가변 자료형)
- 복사가 필요하면 b = a.copy() 또는 a[:]
- id(), is 로 같은 객체인지 확인

**튜플과 언패킹**

- 튜플 (1, 2, 3): 바꿀 수 없는 리스트
- x, y = 3, 5 : 여러 변수에 한 번에
- x, y = y, x : 값 교환
- first, *rest = [1, 2, 3, 4] : 나머지 모으기

**여러 값 입력받기**

- input().split() → 공백 기준 문자열 리스트
- map(int, 리스트) → 모든 원소를 정수로
- a, b = map(int, input().split())
- 입력은 항상 문자열이라는 점을 잊지 말자

### 예제

**예제 1. 가로·세로 한 줄 입력** — 예시 입력: 12 7 (입력 예시: 12 7)

```python
w, h = map(int, input('가로 세로: ').split())
print(f'넓이 {w * h}, 둘레 {2 * (w + h)}')
```

실행 결과:

```text
가로 세로: 12 7
넓이 84, 둘레 38
```

**예제 2. 값 교환의 두 방법** — 임시 변수 vs 파이썬식

```python
a, b = 3, 8
temp = a
a = b
b = temp
print(a, b)
a, b = b, a
print(a, b)
```

실행 결과:

```text
8 3
3 8
```

**예제 3. 참조 때문에 생기는 일** — 모둠 명단을 복사했다고 생각했는데…

```python
team1 = ['하늘', '바다']
team2 = team1
team2.append('별')
print('1모둠:', team1)
team3 = team1[:]
team3.append('달')
print('1모둠:', team1, '/ 3모둠:', team3)
```

실행 결과:

```text
1모둠: ['하늘', '바다', '별']
1모둠: ['하늘', '바다', '별'] / 3모둠: ['하늘', '바다', '별', '달']
```

**예제 4. 자료형 확인하기** — type()으로 변수에 담긴 값의 종류

```python
for v in [3, 3.0, '3', [3], (3,), {'n': 3}, True]:
    print(repr(v), type(v).__name__)
```

실행 결과:

```text
3 int
3.0 float
'3' str
[3] list
(3,) tuple
{'n': 3} dict
True bool
```

### 문제와 해설

**문제 1.** 한 줄에 세 수(예: 80 95 70)를 입력받아 합계와 평균을 출력하라. (입력 예시: 80 95 70)

예시 답안:

```python
a, b, c = map(int, input('세 점수: ').split())
print(a + b + c, (a + b + c) / 3)
```

실행 결과:

```text
세 점수: 80 95 70
245 81.66666666666667
```

**문제 2.** x=1, y=2, z=3 을 한 줄 다중 할당으로 x=3, y=1, z=2 로 회전시켜라.

예시 답안:

```python
x, y, z = 1, 2, 3
x, y, z = z, x, y
print(x, y, z)
```

실행 결과:

```text
3 1 2
```

**문제 3.** a = [1, 2, 3]; b = a; b[0] = 100 이후 a를 출력하면? 예측 후 copy()로 문제를 해결하라.

예시 답안:

```python
a = [1, 2, 3]
b = a
b[0] = 100
print(a)       # [100, 2, 3]
a = [1, 2, 3]
b = a.copy()
b[0] = 100
print(a, b)
```

실행 결과:

```text
[100, 2, 3]
[1, 2, 3] [100, 2, 3]
```

**문제 4.** 점수 리스트 [90, 85, 77, 64]에서 첫 점수와 나머지를 *로 분리해 출력하라.

예시 답안:

```python
first, *rest = [90, 85, 77, 64]
print(first, rest)
```

실행 결과:

```text
90 [85, 77, 64]
```

**문제 5.** 생년월일 '2015-03-28'을 split('-')과 map(int, …)으로 연·월·일 정수로 나누고 2026년 기준 나이를 구하라.

예시 답안:

```python
y, m, d = map(int, '2015-03-28'.split('-'))
print(y, m, d, 2026 - y)
```

실행 결과:

```text
2015 3 28 11
```

**문제 6.** 튜플 t = (1, 2, 3)의 원소를 바꾸려 하면 어떤 에러가 나는가? 확인하고 리스트로 바꿔 수정하라.

예시 답안:

```python
t = (1, 2, 3)
try:
    t[0] = 9
except TypeError as e:
    print('에러:', e)
lst = list(t)
lst[0] = 9
print(lst)
```

실행 결과:

```text
에러: 'tuple' object does not support item assignment
[9, 2, 3]
```

### 교실로 연결하기

- 초등 수업 연계: ‘변수는 상자인가, 이름표인가?’는 초등 프로그래밍 수업에서 자주 쓰이는 비유의 한계를 짚는 토론 주제다. 교재의 ‘과일 바구니 팻말’ 비유를 참조 개념까지 확장해 보자.
- 과제: ‘변수 비유’ 비교 활동지: 상자 비유와 이름표 비유가 각각 설명하는/못 하는 상황을 코드 예시와 함께 정리.

---

## 05차시. 리스트 심화: 2차원 리스트와 컴프리헨션

교재: 1부 2장 04 리스트 (pp.45–47) 심화

**학습 목표**

1. 리스트 메서드와 슬라이싱(간격 포함)을 자유롭게 쓴다
2. 2차원 리스트로 표 자료(좌석표, 성적표)를 다룬다
3. 리스트 컴프리헨션으로 자료를 변환·선택한다

### 개념

**리스트 메서드 총정리**

- 추가: append, insert, extend / 삭제: remove, pop, del, clear
- 탐색: index, count, in / 정렬: sort, reverse, sorted
- 슬라이싱 [시작:끝:간격] : nums[::2] 짝수 번째 원소
- sort()는 원본 변경·None 반환, sorted()는 새 리스트

**2차원 리스트**

- 리스트 안에 리스트 = 행과 열이 있는 표
- table[행][열] 로 접근
- 중첩 for 로 전체를 순회
- 주의: [[0]*3]*3 은 같은 행을 3번 참조 → 컴프리헨션 사용

**리스트 컴프리헨션**

- [식 for x in 반복가능 if 조건]
- 변환: [x * 2 for x in nums]
- 선택: [x for x in nums if x % 2 == 0]
- 2차원 생성: [[0] * 3 for _ in range(3)]

### 예제

**예제 1. 성적표 (2차원)** — 행: 학생, 열: 과목 → 학생별 합계

```python
names = ['하늘', '바다', '별']
scores = [[90, 85, 77],
          [72, 95, 88],
          [64, 70, 99]]
for name, row in zip(names, scores):
    print(name, row, sum(row))
```

실행 결과:

```text
하늘 [90, 85, 77] 252
바다 [72, 95, 88] 255
별 [64, 70, 99] 233
```

**예제 2. 과목별(열) 평균** — 열 단위로 모으기

```python
scores = [[90, 85, 77],
          [72, 95, 88],
          [64, 70, 99]]
for c, subject in enumerate(['국어', '수학', '과학']):
    col = [row[c] for row in scores]
    print(subject, round(sum(col) / len(col), 1))
```

실행 결과:

```text
국어 75.3
수학 83.3
과학 88.0
```

**예제 3. [[0]*3]*3 의 함정** — 같은 행이 복제되어 함께 바뀐다

```python
bad = [[0] * 3] * 3
bad[0][0] = 1
print(bad)
good = [[0] * 3 for _ in range(3)]
good[0][0] = 1
print(good)
```

실행 결과:

```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

**예제 4. 좌석 자리 바꾸기** — shuffle 후 2차원으로 재배치

```python
import random
random.seed(5)
kids = ['가', '나', '다', '라', '마', '바']
random.shuffle(kids)
seats = [kids[i:i + 3] for i in range(0, 6, 3)]
for row in seats:
    print(row)
```

실행 결과:

```text
['나', '가', '라']
['바', '다', '마']
```

### 문제와 해설

**문제 1.** [3, 8, 1, 9, 4, 7]에서 짝수 번째 인덱스 원소와 역순 리스트를 슬라이싱으로 출력하라.

예시 답안:

```python
nums = [3, 8, 1, 9, 4, 7]
print(nums[::2], nums[::-1])
```

실행 결과:

```text
[3, 1, 4] [7, 4, 9, 1, 8, 3]
```

**문제 2.** 1~20 중 홀수의 제곱만 모은 리스트를 컴프리헨션으로 만들어라.

예시 답안:

```python
print([x * x for x in range(1, 21) if x % 2 == 1])
```

실행 결과:

```text
[1, 9, 25, 49, 81, 121, 169, 225, 289, 361]
```

**문제 3.** 3×3 성적표 [[90,85,77],[72,95,88],[64,70,99]]의 전체 최고점과 그 위치(행, 열)를 찾아라.

예시 답안:

```python
t = [[90, 85, 77], [72, 95, 88], [64, 70, 99]]
best = (t[0][0], 0, 0)
for r in range(3):
    for c in range(3):
        if t[r][c] > best[0]:
            best = (t[r][c], r, c)
print(best)
```

실행 결과:

```text
(99, 2, 2)
```

**문제 4.** 2차원 리스트 [[1,2,3],[4,5,6]]의 행과 열을 바꾼(전치) 리스트를 만들어라.

예시 답안:

```python
m = [[1, 2, 3], [4, 5, 6]]
t = [[m[r][c] for r in range(len(m))] for c in range(len(m[0]))]
print(t)
```

실행 결과:

```text
[[1, 4], [2, 5], [3, 6]]
```

**문제 5.** ['사과','배','사과','귤','배','사과']에서 중복을 제거하되 처음 나온 순서를 유지하라.

예시 답안:

```python
items = ['사과', '배', '사과', '귤', '배', '사과']
uniq = []
for x in items:
    if x not in uniq:
        uniq.append(x)
print(uniq)
```

실행 결과:

```text
['사과', '배', '귤']
```

**문제 6.** 9×9 곱셈표를 2차원 리스트로 만들고 7단(인덱스 6)의 행을 출력하라.

예시 답안:

```python
table = [[r * c for c in range(1, 10)] for r in range(1, 10)]
print(table[6])
```

실행 결과:

```text
[7, 14, 21, 28, 35, 42, 49, 56, 63]
```

### 교실로 연결하기

- 초등 수업 연계: 좌석표·시간표·성적표는 모두 2차원 자료다. 초등 ‘표와 그래프’ 단원에서 행과 열을 읽는 활동을 코드의 [행][열] 인덱스와 연결해 지도할 수 있다.
- 과제: 5×5 빙고판을 2차원 리스트로 만들고(1~25 무작위), 가로·세로 빙고 여부를 검사하는 함수 작성.

---

## 06차시. 딕셔너리·집합·불리언 심화

교재: 1부 2장 05 딕셔너리, 06 불리언 (pp.48–53) 심화

**학습 목표**

1. 딕셔너리를 순회하고 빈도를 세는 패턴을 익힌다
2. 집합(set)으로 중복 제거와 교집합·합집합을 계산한다
3. 참·거짓 판정 규칙과 and/or 단락 평가를 이해한다

### 개념

**딕셔너리 순회와 빈도 세기**

- for k in d / for v in d.values() / for k, v in d.items()
- 빈도: d[x] = d.get(x, 0) + 1
- Key는 바꿀 수 없는 값(문자, 숫자, 튜플)만 가능
- sorted(d.items(), key=…)로 값 기준 정렬

**집합(set)**

- {1, 2, 3} : 순서 없음, 중복 없음
- & 교집합, | 합집합, - 차집합
- 리스트 중복 제거: set(리스트)
- in 검사가 리스트보다 빠르다

**불리언 심화 (교재 표 1.2.1)**

- 거짓: False, 0, 0.0, '', [], (), {}, None
- 그 외 값은 모두 참 → if 리스트: 로 비었는지 검사
- A and B : A가 거짓이면 B는 계산하지 않는다 (단락 평가)
- A or B : A가 참이면 A를 돌려준다 → 기본값 패턴

### 예제

**예제 1. 급식 메뉴 투표 결과** — 빈도 세기 + 최다 득표

```python
votes = '짜장 피자 짜장 치킨 짜장 피자 치킨 짜장'.split()
cnt = {}
for v in votes:
    cnt[v] = cnt.get(v, 0) + 1
for menu, n in sorted(cnt.items(), key=lambda x: -x[1]):
    print(f'{menu:<4}', '■' * n, n)
print('1위:', max(cnt, key=cnt.get))
```

실행 결과:

```text
짜장   ■■■■ 4
피자   ■■ 2
치킨   ■■ 2
1위: 짜장
```

**예제 2. 방과후 수강생 분석** — 집합 연산으로 겹치는 학생 찾기

```python
coding = {'하늘', '바다', '별', '달'}
soccer = {'바다', '해', '달', '산'}
print('둘 다:', sorted(coding & soccer))
print('코딩만:', sorted(coding - soccer))
print('전체 인원:', len(coding | soccer))
```

실행 결과:

```text
둘 다: ['달', '바다']
코딩만: ['별', '하늘']
전체 인원: 6
```

**예제 3. 영어 단어장 퀴즈** — 예시 입력: 사과, 포도, 귤 (입력 예시: 사과 / 포도 / 귤)

```python
words = {'apple': '사과', 'grape': '포도', 'pear': '배'}
score = 0
for eng, kor in words.items():
    if input(f'{eng} 뜻? ') == kor:
        score += 1
print(f'{score}/{len(words)}')
```

실행 결과:

```text
apple 뜻? 사과
grape 뜻? 포도
pear 뜻? 귤
2/3
```

**예제 4. 중첩 딕셔너리** — 학생별 상세 정보

```python
cls = {
    '하늘': {'번호': 1, '취미': ['축구', '독서']},
    '바다': {'번호': 2, '취미': ['그림']},
}
print(cls['하늘']['취미'][1])
for name, info in cls.items():
    print(info['번호'], name, ', '.join(info['취미']))
```

실행 결과:

```text
독서
1 하늘 축구, 독서
2 바다 그림
```

### 문제와 해설

**문제 1.** 문장 'the cat and the hat and the bat'에서 단어별 빈도를 딕셔너리로 세어라.

예시 답안:

```python
cnt = {}
for w in 'the cat and the hat and the bat'.split():
    cnt[w] = cnt.get(w, 0) + 1
print(cnt)
```

실행 결과:

```text
{'the': 3, 'cat': 1, 'and': 2, 'hat': 1, 'bat': 1}
```

**문제 2.** 문자열 'mississippi'에서 가장 많이 나온 글자와 횟수를 구하라.

예시 답안:

```python
cnt = {}
for ch in 'mississippi':
    cnt[ch] = cnt.get(ch, 0) + 1
best = max(cnt, key=cnt.get)
print(best, cnt[best])
```

실행 결과:

```text
i 4
```

**문제 3.** 1~30 중 2의 배수 집합 A, 3의 배수 집합 B를 만들고 A∩B, A∪B의 원소 개수를 구하라.

예시 답안:

```python
A = set(range(2, 31, 2))
B = set(range(3, 31, 3))
print(sorted(A & B), len(A & B), len(A | B))
```

실행 결과:

```text
[6, 12, 18, 24, 30] 5 20
```

**문제 4.** 딕셔너리 {'하늘':85,'바다':92,'별':70}을 점수 높은 순으로 정렬해 출력하라.

예시 답안:

```python
d = {'하늘': 85, '바다': 92, '별': 70}
for k, v in sorted(d.items(), key=lambda x: x[1], reverse=True):
    print(k, v)
```

실행 결과:

```text
바다 92
하늘 85
별 70
```

**문제 5.** 영한 사전 {'cat':'고양이','dog':'개'}를 뒤집어 한영 사전을 만들어라.

예시 답안:

```python
ek = {'cat': '고양이', 'dog': '개'}
ke = {v: k for k, v in ek.items()}
print(ke)
```

실행 결과:

```text
{'고양이': 'cat', '개': 'dog'}
```

**문제 6.** 0, '', '0', [], [[]], None, ' ' 각각의 bool 값을 표로 출력하고 이유를 설명하라.

예시 답안:

```python
for v in [0, '', '0', [], [[]], None, ' ']:
    print(f'{v!r:>6} → {bool(v)}')
# '0'·' '·[[]] 는 비어 있지 않으므로 참
```

실행 결과:

```text
     0 → False
    '' → False
   '0' → True
    [] → False
  [[]] → True
  None → False
   ' ' → True
```

### 교실로 연결하기

- 초등 수업 연계: 학급 투표·설문 결과 정리, 방과후 신청 명단 비교는 교사가 바로 쓰는 기능이다. 집합 연산은 초등 ‘분류하기’와 벤 다이어그램 활동의 디지털 버전이다.
- 과제: 반 친구 10명의 ‘좋아하는 과목’ 설문 자료로 빈도표·막대그래프·최다 응답 과목을 출력.

---

## 07차시. 조건문 심화: 판단 설계와 테스트

교재: 1부 3장 조건문 (pp.54–71) 심화

**학습 목표**

1. 순서도·의사코드로 조건 판단을 먼저 설계한다
2. 중첩 if와 elif, 조건 표현식을 상황에 맞게 고른다
3. 경계값 테스트로 조건문의 오류를 찾는다

### 개념

**설계 먼저: 순서도와 의사코드**

- 마름모 = 판단(if), 직사각형 = 처리, 평행사변형 = 입출력
- 의사코드: ‘만약 점수가 90 이상이면 A’ 처럼 말로 쓰기
- 모든 경우가 빠짐없이, 겹치지 않게 나뉘었는지 확인
- 초등 정보 교육과정의 ‘알고리즘 표현’ 성취기준과 연결

**elif 순서와 중첩**

- elif 는 위에서부터 첫 번째 참만 실행 → 순서가 중요
- score >= 60 을 먼저 검사하면 90점도 ‘D’가 되는 버그
- 독립적인 조건 → if 여러 개 / 배타적 조건 → elif
- 조건 표현식: 결과 = A if 조건 else B

**경계값 테스트**

- ‘이상/초과’ 경계에서 오류가 가장 많이 난다
- 경계 값, 경계-1, 경계+1 을 모두 넣어 본다
- assert 조건 : 거짓이면 AssertionError로 알려 준다
- 테스트 표를 먼저 만들고 코드를 작성 (테스트 주도)

### 예제

**예제 1. 버스 요금 판별** — 나이별 요금 + 경계값 확인

```python
def bus_fare(age):
    if age < 8 or age >= 65:
        return 0
    elif age <= 12:
        return 450
    elif age <= 18:
        return 1000
    return 1500

for age in [7, 8, 12, 13, 18, 19, 64, 65]:
    print(f'{age:>2}세 {bus_fare(age):>5}원')
```

실행 결과:

```text
 7세     0원
 8세   450원
12세   450원
13세  1000원
18세  1000원
19세  1500원
64세  1500원
65세     0원
```

**예제 2. 세 수 정렬 (중첩 if)** — sorted 없이 세 수를 작은 순으로

```python
a, b, c = 7, 2, 5
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a
print(a, b, c)
```

실행 결과:

```text
2 5 7
```

**예제 3. 가위바위보 판정** — 경우를 줄이는 아이디어: 이기는 쌍 목록

```python
win = [('가위', '보'), ('바위', '가위'), ('보', '바위')]
for me, you in [('가위', '보'), ('보', '가위'), ('바위', '바위')]:
    if me == you:
        r = '비김'
    elif (me, you) in win:
        r = '이김'
    else:
        r = '짐'
    print(me, 'vs', you, '→', r)
```

실행 결과:

```text
가위 vs 보 → 이김
보 vs 가위 → 짐
바위 vs 바위 → 비김
```

**예제 4. 조건 표현식** — 한 줄로 쓰는 if ~ else

```python
for n in range(1, 7):
    kind = '짝수' if n % 2 == 0 else '홀수'
    print(n, kind, end=' / ')
```

실행 결과:

```text
1 홀수 / 2 짝수 / 3 홀수 / 4 짝수 / 5 홀수 / 6 짝수 / 
```

### 문제와 해설

**문제 1.** BMI = 몸무게(kg) / 키(m)² 를 계산해 18.5 미만 저체중, 23 미만 정상, 25 미만 과체중, 그 외 비만으로 판정하는 함수를 만들고 경계값으로 테스트하라.

예시 답안:

```python
def bmi_level(w, h):
    bmi = w / h ** 2
    if bmi < 18.5:
        return '저체중'
    elif bmi < 23:
        return '정상'
    elif bmi < 25:
        return '과체중'
    return '비만'

print(bmi_level(50, 1.65), bmi_level(68, 1.70), bmi_level(80, 1.70))
```

실행 결과:

```text
저체중 과체중 비만
```

**문제 2.** 아래 코드의 버그를 찾아 고쳐라: if s >= 70: C / elif s >= 80: B / elif s >= 90: A

예시 답안:

```python
def grade(s):
    if s >= 90:
        return 'A'
    elif s >= 80:
        return 'B'
    elif s >= 70:
        return 'C'
    return 'F'

print([grade(s) for s in [95, 85, 75, 65]])
```

실행 결과:

```text
['A', 'B', 'C', 'F']
```

**문제 3.** 월(1~12)을 받아 계절을 돌려주는 함수를 만들고, 1~12월 전체를 테스트 표로 출력하라. (3–5 봄, 6–8 여름, 9–11 가을, 12–2 겨울)

예시 답안:

```python
def season(m):
    if 3 <= m <= 5:
        return '봄'
    elif 6 <= m <= 8:
        return '여름'
    elif 9 <= m <= 11:
        return '가을'
    return '겨울'

print([(m, season(m)) for m in range(1, 13)])
```

실행 결과:

```text
[(1, '겨울'), (2, '겨울'), (3, '봄'), (4, '봄'), (5, '봄'), (6, '여름'), (7, '여름'), (8, '여름'), (9, '가을'), (10, '가을'), (11, '가을'), (12, '겨울')]
```

**문제 4.** 연·월을 받아 그 달의 날수를 돌려주는 days_in_month(y, m)을 만들어라. (윤년 2월 29일)

예시 답안:

```python
def days_in_month(y, m):
    if m == 2:
        leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        return 29 if leap else 28
    elif m in [4, 6, 9, 11]:
        return 30
    return 31

print(days_in_month(2024, 2), days_in_month(2026, 2), days_in_month(2026, 4))
```

실행 결과:

```text
29 28 30
```

**문제 5.** 세 변의 길이로 삼각형의 종류를 각에 따라(예각·직각·둔각) 판별하라. (가장 긴 변 c: c² 와 a²+b² 비교)

예시 답안:

```python
def tri_angle(a, b, c):
    a, b, c = sorted([a, b, c])
    if a + b <= c:
        return '삼각형 아님'
    if c * c == a * a + b * b:
        return '직각'
    return '둔각' if c * c > a * a + b * b else '예각'

print(tri_angle(3, 4, 5), tri_angle(4, 5, 6), tri_angle(2, 3, 4), tri_angle(1, 2, 3))
```

실행 결과:

```text
직각 예각 둔각 삼각형 아님
```

**문제 6.** assert를 사용해 위 days_in_month 함수의 테스트 4개를 작성하라. (모두 통과하면 ‘테스트 통과’ 출력)

예시 답안:

```python
def days_in_month(y, m):
    if m == 2:
        return 29 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 28
    return 30 if m in [4, 6, 9, 11] else 31

assert days_in_month(2000, 2) == 29
assert days_in_month(1900, 2) == 28
assert days_in_month(2026, 9) == 30
assert days_in_month(2026, 12) == 31
print('테스트 통과')
```

실행 결과:

```text
테스트 통과
```

### 교실로 연결하기

- 초등 수업 연계: 초4 ‘각도와 삼각형’, 초5 ‘이상·이하·초과·미만’에서 경계값 오개념이 잦다. 학생이 만든 판별 규칙을 테스트 표로 검증하는 활동은 수학적 정당화 지도와 맞닿아 있다.
- 과제: ‘우리 학교 도서 연체료 규칙’(가상)을 순서도 → 의사코드 → 함수 → 경계값 테스트 순으로 완성.

---

## 08차시. 조건문 응용과 예외 처리

교재: 1부 3장 03–04 + 입력 검증 확장

**학습 목표**

1. try ~ except로 잘못된 입력에 대처한다
2. 입력 검증 → 처리 → 출력 구조의 견고한 프로그램을 만든다
3. 조건문 미니 프로젝트(요금 계산기)를 완성한다

### 개념

**예외 처리 try ~ except**

- try: 실행해 볼 코드 / except 에러종류: 실패했을 때
- int('열') → ValueError, 10 / 0 → ZeroDivisionError
- else: 성공했을 때, finally: 항상
- 에러를 숨기지 말고 사용자에게 친절한 안내를

**입력 검증 패턴**

- isdigit(): 숫자 문자열인지 검사
- 범위 검사: if not 1 <= n <= 100
- 올바른 입력이 들어올 때까지 while True + break
- 검증 → 처리 → 출력을 함수로 분리

**조건문 리팩터링**

- 반복되는 if 덩어리 → 딕셔너리 조회로
- 요금표·등급표 같은 규칙은 자료로 분리
- 규칙이 바뀌어도 코드 대신 자료만 수정
- 읽기 쉬운 코드 = 유지보수가 쉬운 코드

### 예제

**예제 1. 올바른 점수가 들어올 때까지** — 예시 입력: 백점, 120, 85 (입력 예시: 백점 / 120 / 85)

```python
while True:
    text = input('점수(0~100): ')
    try:
        score = int(text)
    except ValueError:
        print('숫자로 입력하세요')
        continue
    if 0 <= score <= 100:
        break
    print('0~100 사이로 입력하세요')
print('입력 완료:', score)
```

실행 결과:

```text
점수(0~100): 백점
숫자로 입력하세요
점수(0~100): 120
0~100 사이로 입력하세요
점수(0~100): 85
입력 완료: 85
```

**예제 2. 놀이공원 요금 계산기** — 나이 구분 + 단체 할인

```python
def ticket(age, count):
    if age < 3:
        unit = 0
    elif age < 13:
        unit = 15000
    elif age < 19:
        unit = 25000
    else:
        unit = 35000
    total = unit * count
    if count >= 10:
        total = int(total * 0.9)
    return total

print(ticket(10, 4), ticket(10, 12), ticket(30, 2))
```

실행 결과:

```text
60000 162000 70000
```

**예제 3. 안전한 나눗셈 함수** — 실패하면 None 반환

```python
def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_div(10, 4), safe_div(1, 0))
```

실행 결과:

```text
2.5 None
```

**예제 4. 자료로 분리한 등급 규칙** — (기준, 등급) 목록을 차례로 검사

```python
rules = [(90, '매우 잘함'), (80, '잘함'), (70, '보통'), (0, '노력 요함')]
def level(score):
    for cut, name in rules:
        if score >= cut:
            return name

print([level(s) for s in [95, 82, 71, 30]])
```

실행 결과:

```text
['매우 잘함', '잘함', '보통', '노력 요함']
```

### 문제와 해설

**문제 1.** 정수를 입력받아 숫자가 아니면 ‘다시 입력’ 후 재입력, 맞으면 짝/홀을 출력하라. (입력 예: 다섯, 5) (입력 예시: 다섯 / 5)

예시 답안:

```python
while True:
    try:
        n = int(input('정수: '))
        break
    except ValueError:
        print('다시 입력')
print('짝수' if n % 2 == 0 else '홀수')
```

실행 결과:

```text
정수: 다섯
다시 입력
정수: 5
홀수
```

**문제 2.** 두 수와 연산자(+,-,*,/)를 받아 계산하는 계산기 함수를 만들고, 0으로 나누기와 잘못된 연산자를 처리하라.

예시 답안:

```python
def calc(a, op, b):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b if b != 0 else '0으로 나눌 수 없음'
    return '알 수 없는 연산자'

print(calc(8, '+', 2), calc(8, '/', 0), calc(8, '%', 2))
```

실행 결과:

```text
10 0으로 나눌 수 없음 알 수 없는 연산자
```

**문제 3.** 택배 요금: 2kg 이하 4000원, 5kg 이하 5000원, 10kg 이하 6500원, 초과 시 접수 불가. 제주는 +3000원. 함수로 구현하라.

예시 답안:

```python
def parcel(kg, jeju=False):
    if kg <= 2:
        fee = 4000
    elif kg <= 5:
        fee = 5000
    elif kg <= 10:
        fee = 6500
    else:
        return '접수 불가'
    return fee + 3000 if jeju else fee

print(parcel(1.5), parcel(5, True), parcel(12))
```

실행 결과:

```text
4000 8000 접수 불가
```

**문제 4.** 문자열이 올바른 시각 'HH:MM'(00~23, 00~59)인지 검사하는 함수를 만들어라. ('09:30', '24:00', '12:61', '9시')

예시 답안:

```python
def valid_time(s):
    parts = s.split(':')
    if len(parts) != 2 or not (parts[0].isdigit() and parts[1].isdigit()):
        return False
    h, m = int(parts[0]), int(parts[1])
    return 0 <= h <= 23 and 0 <= m <= 59

print([valid_time(t) for t in ['09:30', '24:00', '12:61', '9시']])
```

실행 결과:

```text
[True, False, False, False]
```

**문제 5.** 딕셔너리 {'A':4.5,'B':3.5,'C':2.5,'F':0}로 학점 리스트 ['A','B','B','C']의 평균 평점을 구하라. 없는 학점이 있으면 무시하라.

예시 답안:

```python
gp = {'A': 4.5, 'B': 3.5, 'C': 2.5, 'F': 0}
grades = ['A', 'B', 'B', 'C', 'Z']
valid = [gp[g] for g in grades if g in gp]
print(round(sum(valid) / len(valid), 2))
```

실행 결과:

```text
3.5
```

**문제 6.** try/except/else/finally 가 실행되는 순서를 int('7')과 int('칠') 두 경우로 출력해 비교하라.

예시 답안:

```python
for t in ['7', '칠']:
    try:
        n = int(t)
    except ValueError:
        print(t, 'except')
    else:
        print(t, 'else', n)
    finally:
        print(t, 'finally')
```

실행 결과:

```text
7 else 7
7 finally
칠 except
칠 finally
```

### 교실로 연결하기

- 초등 수업 연계: 초등학생은 예상치 못한 입력을 자주 한다. ‘아이가 엉뚱한 답을 넣어도 멈추지 않는 프로그램’은 교사용 학습 도구의 필수 조건이다.
- 과제: 중간 프로젝트: 입력 검증이 포함된 ‘우리 반 요금/점수/판별’ 계산기 (순서도 + 코드 + 테스트 표 제출).

---

## 09차시. for 반복문 심화: 순회 도구와 누적 패턴

교재: 1부 4장 01 for 반복문 (pp.74–82) 심화

**학습 목표**

1. enumerate, zip, range를 상황에 맞게 사용한다
2. 합·곱·개수·최댓값의 누적 패턴을 일반화한다
3. 중첩 반복의 실행 횟수를 예측한다

### 개념

**순회 도구**

- enumerate(리스트, start=1): (번호, 값) 쌍
- zip(A, B): 두 리스트를 나란히
- range(시작, 끝, 간격): 수열 만들기
- reversed(), sorted() 와 함께 쓰기

**누적 패턴 4가지**

- 합: total = 0 → total += x
- 곱: prod = 1 → prod *= x
- 개수: cnt = 0 → if 조건: cnt += 1
- 최댓값: best = 첫 원소 → if x > best: best = x

**중첩 반복의 비용**

- 바깥 n번 × 안쪽 m번 = n×m번 실행
- 안쪽 범위가 바깥 변수에 의존: 1+2+…+n = n(n+1)/2
- 실행 횟수를 세는 변수로 직접 확인
- 알고리즘 효율의 첫 감각

### 예제

**예제 1. 출석부 번호 붙이기** — enumerate로 1번부터

```python
names = ['김하늘', '이바다', '박별', '최달']
for no, name in enumerate(names, start=1):
    print(f'{no:02d}번 {name}')
```

실행 결과:

```text
01번 김하늘
02번 이바다
03번 박별
04번 최달
```

**예제 2. 두 반 점수 비교** — zip으로 나란히 순회

```python
a = [80, 75, 92, 60]
b = [85, 70, 92, 66]
for i, (x, y) in enumerate(zip(a, b), 1):
    mark = '=' if x == y else ('▲' if x > y else '▼')
    print(f'{i}번 문항 1반 {x} {mark} 2반 {y}')
```

실행 결과:

```text
1번 문항 1반 80 ▼ 2반 85
2번 문항 1반 75 ▲ 2반 70
3번 문항 1반 92 = 2반 92
4번 문항 1반 60 ▼ 2반 66
```

**예제 3. 피보나치 수열** — 두 값을 동시에 갱신

```python
a, b = 1, 1
fib = []
for _ in range(12):
    fib.append(a)
    a, b = b, a + b
print(fib)
```

실행 결과:

```text
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
```

**예제 4. 숫자 패턴 표** — 중첩 반복 + 서식

```python
for i in range(1, 6):
    row = ''
    for j in range(1, i + 1):
        row += f'{j:3}'
    print(row)
```

실행 결과:

```text
  1
  1  2
  1  2  3
  1  2  3  4
  1  2  3  4  5
```

### 문제와 해설

**문제 1.** 리스트 [12, 7, 25, 3, 18]에서 max() 없이 최댓값과 그 인덱스를 함께 구하라. (enumerate 사용)

예시 답안:

```python
nums = [12, 7, 25, 3, 18]
best_i, best = 0, nums[0]
for i, x in enumerate(nums):
    if x > best:
        best_i, best = i, x
print(best, best_i)
```

실행 결과:

```text
25 2
```

**문제 2.** 이름 리스트와 생일 리스트를 zip으로 묶어 딕셔너리를 만들어라. ['하늘','바다'], ['03-28','11-02']

예시 답안:

```python
names = ['하늘', '바다']
bdays = ['03-28', '11-02']
print(dict(zip(names, bdays)))
```

실행 결과:

```text
{'하늘': '03-28', '바다': '11-02'}
```

**문제 3.** 1부터 n까지 홀수의 합이 n² 이 됨을 n = 1~8 에 대해 확인하라. (1, 1+3, 1+3+5, …)

예시 답안:

```python
total = 0
for n in range(1, 9):
    total += 2 * n - 1
    print(n, total, total == n * n)
```

실행 결과:

```text
1 1 True
2 4 True
3 9 True
4 16 True
5 25 True
6 36 True
7 49 True
8 64 True
```

**문제 4.** 문자열 'Python Is Fun'에서 대문자 개수, 소문자 개수, 공백 개수를 for 한 번으로 세어라.

예시 답안:

```python
up = low = sp = 0
for ch in 'Python Is Fun':
    if ch.isupper():
        up += 1
    elif ch.islower():
        low += 1
    elif ch == ' ':
        sp += 1
print(up, low, sp)
```

실행 결과:

```text
3 8 2
```

**문제 5.** 100원, 50원, 10원 동전으로 500원을 만드는 방법의 수를 중첩 반복으로 구하라.

예시 답안:

```python
ways = 0
for a in range(0, 6):
    for b in range(0, 11):
        for c in range(0, 51):
            if 100 * a + 50 * b + 10 * c == 500:
                ways += 1
print(ways)
```

실행 결과:

```text
36
```

**문제 6.** for i in range(n): for j in range(i, n): 의 안쪽 실행 횟수를 n = 5, 10, 20 에 대해 세고 규칙을 찾아라.

예시 답안:

```python
for n in [5, 10, 20]:
    cnt = 0
    for i in range(n):
        for j in range(i, n):
            cnt += 1
    print(n, cnt, n * (n + 1) // 2)
```

실행 결과:

```text
5 15 15
10 55 55
20 210 210
```

### 교실로 연결하기

- 초등 수업 연계: ‘1+3+5+… = n²’ 같은 규칙을 학생이 데이터로 추측하고 그림(점 배열)으로 설명하게 하면, 코딩이 수학적 추론의 도구가 된다. 동전 문제는 초등 ‘경우의 수’ 탐구로 연결된다.
- 과제: 1~100에서 각 자릿수의 합이 10인 수를 모두 찾고 개수를 세는 프로그램 + 결과 규칙 설명.

---

## 10차시. while 반복문 심화: 조건 반복과 시뮬레이션

교재: 1부 4장 02 while 반복문 (pp.83–86) 심화

**학습 목표**

1. 반복 횟수를 모를 때 while로 종료 조건을 설계한다
2. 센티넬(종료 신호) 입력과 무한 루프 탈출을 구현한다
3. while로 저축·성장 같은 변화 과정을 시뮬레이션한다

### 개념

**while 설계 3요소**

- ① 초기값: 반복 전에 변수 준비
- ② 조건: 언제까지 반복할지
- ③ 갱신: 조건을 언젠가 거짓으로 만드는 코드
- 셋 중 하나라도 빠지면 무한 루프 또는 0회 반복

**센티넬과 while True**

- 센티넬: ‘끝’을 알리는 특별한 입력 (0, 'q' …)
- while True: 와 break 로 종료 지점을 명확히
- for와 while 비교 (교재 그림): 횟수 vs 조건
- 최대 반복 횟수를 정해 두면 안전

**시뮬레이션**

- 상태 변수를 정하고 한 단계씩 변화를 반복
- 예: 저축액, 인구, 키, 물의 양
- 조건에 도달한 ‘시점’을 찾는 데 while이 적합
- 표로 출력하면 변화 양상을 한눈에

### 예제

**예제 1. 이분 탐색 업다운** — 컴퓨터가 1~100의 숫자를 최소 횟수로 맞히기

```python
secret = 73
lo, hi, tries = 1, 100, 0
while lo <= hi:
    mid = (lo + hi) // 2
    tries += 1
    if mid == secret:
        break
    elif mid < secret:
        lo = mid + 1
    else:
        hi = mid - 1
print(f'{mid}을(를) {tries}번 만에 찾음')
```

실행 결과:

```text
73을(를) 6번 만에 찾음
```

**예제 2. 종이 접기 두께** — 0.1mm 종이를 몇 번 접으면 1m를 넘을까?

```python
thick, n = 0.1, 0
while thick < 1000:
    thick *= 2
    n += 1
print(f'{n}번 접으면 {thick / 10:.1f}cm')
```

실행 결과:

```text
14번 접으면 163.8cm
```

**예제 3. 콩나물 키우기 시뮬레이션** — 매일 20%씩 자라는 콩나물이 30cm가 되는 날

```python
h, day = 2.0, 0
while h < 30:
    day += 1
    h *= 1.2
    if day % 3 == 0:
        print(f'{day}일째 {h:.1f}cm')
print(f'{day}일째 {h:.1f}cm 도달')
```

실행 결과:

```text
3일째 3.5cm
6일째 6.0cm
9일째 10.3cm
12일째 17.8cm
15일째 30.8cm
15일째 30.8cm 도달
```

**예제 4. 자릿수 뒤집기** — % 와 // 로 숫자를 거꾸로

```python
n = 12345
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)
```

실행 결과:

```text
54321
```

### 문제와 해설

**문제 1.** 1, 2, 4, 8, … 처럼 2배씩 늘어날 때 처음으로 1000을 넘는 항과 그 순번을 구하라.

예시 답안:

```python
x, k = 1, 1
while x <= 1000:
    x *= 2
    k += 1
print(k, x)
```

실행 결과:

```text
11 1024
```

**문제 2.** 자연수 n의 자릿수 합을 while로 구하라. (n = 98765)

예시 답안:

```python
n, s = 98765, 0
while n > 0:
    s += n % 10
    n //= 10
print(s)
```

실행 결과:

```text
35
```

**문제 3.** ‘q’를 입력할 때까지 단어를 입력받아 가장 긴 단어를 출력하라. (입력 예: 사과, 바나나, 귤, q) (입력 예시: 사과 / 바나나 / 귤 / q)

예시 답안:

```python
longest = ''
while True:
    w = input('단어(q=끝): ')
    if w == 'q':
        break
    if len(w) > len(longest):
        longest = w
print(longest)
```

실행 결과:

```text
단어(q=끝): 사과
단어(q=끝): 바나나
단어(q=끝): 귤
단어(q=끝): q
바나나
```

**문제 4.** 연 3% 복리로 100만 원을 예금하면 몇 년 뒤 원금의 2배를 넘는가? (원 단위 버림)

예시 답안:

```python
money, year = 1000000, 0
while money < 2000000:
    money = int(money * 1.03)
    year += 1
print(year, money)
```

실행 결과:

```text
24 2032780
```

**문제 5.** 콜라츠 수열에서 1~30 중 1에 도달하는 단계 수가 가장 긴 시작수를 찾아라.

예시 답안:

```python
def steps(n):
    c = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        c += 1
    return c

best = max(range(1, 31), key=steps)
print(best, steps(best))
```

실행 결과:

```text
27 111
```

**문제 6.** 이분 탐색으로 1~1000 의 수를 찾을 때 최악의 경우 몇 번이면 충분한지 모든 수로 실험하라.

예시 답안:

```python
def tries(secret):
    lo, hi, t = 1, 1000, 0
    while True:
        mid = (lo + hi) // 2
        t += 1
        if mid == secret:
            return t
        if mid < secret:
            lo = mid + 1
        else:
            hi = mid - 1

print(max(tries(s) for s in range(1, 1001)))
```

실행 결과:

```text
10
```

### 교실로 연결하기

- 초등 수업 연계: 종이 접기·콩나물 키우기는 초등 과학·수학의 ‘규칙적인 변화’ 탐구와 연결된다. 업다운 게임에서 ‘가운데를 부르는 전략’을 학생이 발견하게 하면 알고리즘적 사고를 자연스럽게 지도할 수 있다.
- 과제: 우리 반 저축 계획 시뮬레이터: 목표 금액·주간 저축액을 입력받아 달성 주와 주별 표 출력.

---

## 11차시. break · continue와 기초 알고리즘

교재: 1부 4장 03 break, continue (pp.87–90) 심화

**학습 목표**

1. break, continue, for-else로 반복의 흐름을 제어한다
2. 선형 탐색과 최댓값 찾기 알고리즘을 직접 구현한다
3. 버블 정렬·선택 정렬로 정렬의 원리를 이해한다

### 개념

**흐름 제어**

- break: 가장 가까운 반복문 하나만 빠져나간다
- continue: 아래 코드를 건너뛰고 다음 반복
- for ~ else: break 없이 끝까지 돌았을 때 else 실행
- ‘찾았다/못 찾았다’ 처리에 for-else가 깔끔

**탐색 알고리즘**

- 선형 탐색: 처음부터 하나씩 비교 → 최대 n번
- 찾으면 break 로 즉시 종료
- 이분 탐색: 정렬된 자료에서 절반씩 → 최대 log₂n번
- 자료가 많을수록 차이가 커진다

**정렬 알고리즘**

- 버블 정렬: 이웃끼리 비교해 큰 값을 뒤로 보낸다
- 선택 정렬: 가장 작은 값을 골라 앞으로
- 한 바퀴 돌 때 교환이 없으면 break (조기 종료)
- sorted()의 원리를 손으로 따라가 보기

### 예제

**예제 1. 소수 판별 (for-else)** — 나누어떨어지는 수를 만나면 break

```python
for n in range(2, 30):
    for d in range(2, n):
        if n % d == 0:
            break
    else:
        print(n, end=' ')
```

실행 결과:

```text
2 3 5 7 11 13 17 19 23 29 
```

**예제 2. continue로 결석생 건너뛰기** — None인 자료는 계산에서 제외

```python
scores = [80, None, 95, 70, None, 88]
total = cnt = 0
for s in scores:
    if s is None:
        continue
    total += s
    cnt += 1
print(f'응시 {cnt}명 평균 {total / cnt:.1f}')
```

실행 결과:

```text
응시 4명 평균 83.2
```

**예제 3. 선택 정렬 과정 보기** — 매 단계 가장 작은 값을 앞으로

```python
a = [29, 10, 14, 37, 13]
for i in range(len(a) - 1):
    m = i
    for j in range(i + 1, len(a)):
        if a[j] < a[m]:
            m = j
    a[i], a[m] = a[m], a[i]
    print(f'{i + 1}단계:', a)
```

실행 결과:

```text
1단계: [10, 29, 14, 37, 13]
2단계: [10, 13, 14, 37, 29]
3단계: [10, 13, 14, 37, 29]
4단계: [10, 13, 14, 29, 37]
```

**예제 4. 탐색 횟수 비교** — 선형 vs 이분 (1~1024에서 1000 찾기)

```python
data = list(range(1, 1025))
t1 = data.index(1000) + 1
lo, hi, t2 = 0, len(data) - 1, 0
while lo <= hi:
    mid = (lo + hi) // 2
    t2 += 1
    if data[mid] == 1000:
        break
    lo, hi = (mid + 1, hi) if data[mid] < 1000 else (lo, mid - 1)
print('선형:', t1, '번 / 이분:', t2, '번')
```

실행 결과:

```text
선형: 1000 번 / 이분: 7 번
```

### 문제와 해설

**문제 1.** 리스트 [3, 8, 15, 4, 22, 9]에서 처음으로 10보다 큰 수와 그 위치를 찾고 즉시 멈춰라.

예시 답안:

```python
nums = [3, 8, 15, 4, 22, 9]
for i, x in enumerate(nums):
    if x > 10:
        print(x, i)
        break
```

실행 결과:

```text
15 2
```

**문제 2.** for-else를 사용해 명단에 ‘별’이 있으면 ‘출석’, 없으면 ‘결석’을 출력하라.

예시 답안:

```python
roster = ['하늘', '바다', '달']
for n in roster:
    if n == '별':
        print('출석')
        break
else:
    print('결석')
```

실행 결과:

```text
결석
```

**문제 3.** 1~50 중 3의 배수와 5의 배수는 continue로 건너뛰고 나머지 수의 합을 구하라.

예시 답안:

```python
total = 0
for i in range(1, 51):
    if i % 3 == 0 or i % 5 == 0:
        continue
    total += i
print(total)
```

실행 결과:

```text
682
```

**문제 4.** 버블 정렬에서 한 바퀴 동안 교환이 없으면 멈추도록 개선하고, 비교 횟수를 세어라. ([1, 2, 3, 5, 4])

예시 답안:

```python
a = [1, 2, 3, 5, 4]
comp = 0
for end in range(len(a) - 1, 0, -1):
    swapped = False
    for i in range(end):
        comp += 1
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
            swapped = True
    if not swapped:
        break
print(a, '비교', comp, '번')
```

실행 결과:

```text
[1, 2, 3, 4, 5] 비교 7 번
```

**문제 5.** 학생 (이름, 키) 리스트를 키 순서로 선택 정렬하라. [('하늘',138),('바다',129),('별',145),('달',133)]

예시 답안:

```python
kids = [('하늘', 138), ('바다', 129), ('별', 145), ('달', 133)]
for i in range(len(kids) - 1):
    m = i
    for j in range(i + 1, len(kids)):
        if kids[j][1] < kids[m][1]:
            m = j
    kids[i], kids[m] = kids[m], kids[i]
print(kids)
```

실행 결과:

```text
[('바다', 129), ('달', 133), ('하늘', 138), ('별', 145)]
```

**문제 6.** 중첩 반복에서 break는 안쪽만 빠져나온다. 3×3 표에서 값 5를 찾으면 두 반복을 모두 멈추도록 플래그 변수를 사용하라.

예시 답안:

```python
t = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
found = False
for r in range(3):
    for c in range(3):
        if t[r][c] == 5:
            found = True
            break
    if found:
        break
print(r, c)
```

실행 결과:

```text
1 1
```

### 교실로 연결하기

- 초등 수업 연계: ‘키 순서로 줄 서기’를 학생이 직접 몸으로 해 보는 언플러그드 정렬 활동과 코드를 나란히 놓으면 알고리즘 개념이 선명해진다. 초등 정보 교육과정의 ‘알고리즘 체험’ 성취기준과 연결된다.
- 과제: 삽입 정렬을 조사해 구현하고, 버블·선택·삽입 정렬의 비교 횟수를 같은 자료로 비교한 표 작성.

---

## 12차시. 내장 함수 심화와 모듈 활용

교재: 1부 5장 01 내장 함수 (pp.93–101) 심화

**학습 목표**

1. sorted·max·min의 key 매개변수와 lambda를 활용한다
2. map·filter·any·all로 자료를 간결하게 처리한다
3. math·random·datetime 모듈로 생활 문제를 해결한다

### 개념

**key와 lambda**

- lambda x: 식 → 이름 없는 한 줄 함수
- sorted(자료, key=lambda x: x[1]) : 두 번째 값 기준 정렬
- max(dict, key=dict.get) : 값이 가장 큰 Key
- len, str.lower 같은 함수도 key로 쓸 수 있다

**map · filter · any · all**

- map(함수, 자료): 모든 원소에 적용
- filter(함수, 자료): 참인 원소만
- any: 하나라도 참? / all: 모두 참?
- 컴프리헨션으로도 같은 일 가능 — 읽기 쉬운 쪽을 선택

**표준 모듈**

- math: sqrt, ceil, floor, gcd, pi, factorial
- random: randint, choice, sample, shuffle, seed
- datetime: date(2026, 12, 25) - date.today() 처럼 날짜 계산
- import 모듈 as 별명 / from 모듈 import 이름

### 예제

**예제 1. 학생 정렬 여러 기준** — 점수 내림차순, 같으면 이름순

```python
kids = [('하늘', 90), ('바다', 85), ('별', 90), ('달', 78)]
for name, s in sorted(kids, key=lambda k: (-k[1], k[0])):
    print(name, s)
```

실행 결과:

```text
별 90
하늘 90
바다 85
달 78
```

**예제 2. 모두 제출했나? any / all** — 과제 제출 현황 점검

```python
submitted = {'하늘': True, '바다': False, '별': True}
print('전원 제출:', all(submitted.values()))
print('제출자 있음:', any(submitted.values()))
print('미제출:', [k for k, v in submitted.items() if not v])
```

실행 결과:

```text
전원 제출: False
제출자 있음: True
미제출: ['바다']
```

**예제 3. 방학까지 D-day와 요일** — datetime 활용

```python
from datetime import date, timedelta
start = date(2026, 12, 6)
vacation = date(2027, 1, 8)
print('D -', (vacation - start).days)
days = '월화수목금토일'
print('방학식:', days[vacation.weekday()] + '요일')
print('100일 후:', start + timedelta(days=100))
```

실행 결과:

```text
D - 33
방학식: 금요일
100일 후: 2027-03-16
```

**예제 4. 주사위 1000번 실험** — random + 빈도 → 확률의 감각

```python
import random
random.seed(1)
cnt = [0] * 7
for _ in range(1000):
    cnt[random.randint(1, 6)] += 1
for face in range(1, 7):
    print(face, '■' * (cnt[face] // 10), cnt[face])
```

실행 결과:

```text
1 ■■■■■■■■■■■■■■■■ 160
2 ■■■■■■■■■■■■■■■■ 166
3 ■■■■■■■■■■■■■■■■ 165
4 ■■■■■■■■■■■■■■■■ 163
5 ■■■■■■■■■■■■■■■■■■ 183
6 ■■■■■■■■■■■■■■■■ 163
```

### 문제와 해설

**문제 1.** 단어 리스트 ['사과','바나나','귤','파인애플']를 글자 수가 긴 순서로 정렬하라.

예시 답안:

```python
words = ['사과', '바나나', '귤', '파인애플']
print(sorted(words, key=len, reverse=True))
```

실행 결과:

```text
['파인애플', '바나나', '사과', '귤']
```

**문제 2.** map을 사용해 '3 14 15 92 65'를 정수 리스트로 바꾸고 filter로 10 이상만 남겨라.

예시 답안:

```python
nums = list(map(int, '3 14 15 92 65'.split()))
print(nums, list(filter(lambda x: x >= 10, nums)))
```

실행 결과:

```text
[3, 14, 15, 92, 65] [14, 15, 92, 65]
```

**문제 3.** 딕셔너리 {'하늘':138,'바다':129,'별':145}에서 키가 가장 큰/작은 학생 이름을 max/min의 key로 구하라.

예시 답안:

```python
h = {'하늘': 138, '바다': 129, '별': 145}
print(max(h, key=h.get), min(h, key=h.get))
```

실행 결과:

```text
별 바다
```

**문제 4.** 자신의 생일까지 남은 날 수와, 생일이 무슨 요일인지 datetime으로 구하라. (기준일 2026-12-06, 생일 2027-03-28)

예시 답안:

```python
from datetime import date
today = date(2026, 12, 6)
bday = date(2027, 3, 28)
print((bday - today).days, '월화수목금토일'[bday.weekday()])
```

실행 결과:

```text
112 일
```

**문제 5.** 동전 던지기 10000번 실험(seed 0)에서 앞면 비율을 구하고 0.5와의 차이를 출력하라.

예시 답안:

```python
import random
random.seed(0)
heads = sum(random.randint(0, 1) for _ in range(10000))
print(heads / 10000, abs(heads / 10000 - 0.5))
```

실행 결과:

```text
0.498 0.0020000000000000018
```

**문제 6.** all을 사용해 비밀번호 규칙(8자 이상, 숫자 포함, 영문 포함)을 검사하는 함수를 만들어라. ('abc12345', 'abcdefgh', '1234')

예시 답안:

```python
def check_pw(pw):
    rules = [len(pw) >= 8,
             any(c.isdigit() for c in pw),
             any(c.isalpha() for c in pw)]
    return all(rules)

print([check_pw(p) for p in ['abc12345', 'abcdefgh', '1234']])
```

실행 결과:

```text
[True, False, False]
```

### 교실로 연결하기

- 초등 수업 연계: 초6 ‘가능성’ 단원은 주사위·동전 실험을 많이 반복할수록 비율이 안정되는 것을 보여 주는 시뮬레이션과 잘 맞는다. D-day 계산기는 학급 행사 안내에 바로 활용할 수 있다.
- 과제: 학급 행사 달력: 행사 이름·날짜 딕셔너리로 오늘 기준 D-day와 요일을 날짜순으로 출력.

---

## 13차시. 사용자 정의 함수 심화: 설계와 분해

교재: 1부 5장 02 사용자 정의 함수 (pp.102–105) 심화

**학습 목표**

1. 위치·키워드·기본값·가변 매개변수를 구분해 사용한다
2. docstring과 테스트로 함수의 약속을 문서화한다
3. 큰 문제를 작은 함수로 분해(하향식 설계)한다

### 개념

**매개변수의 종류**

- 위치 인자: f(1, 2) / 키워드 인자: f(b=2, a=1)
- 기본값: def f(a, b=10) — 기본값 매개변수는 뒤에
- 가변 인자: def total(*nums) → 튜플로 받음
- **opts → 딕셔너리로 받음

**함수의 약속: docstring과 테스트**

- """설명""" 을 함수 첫 줄에 → help(함수)로 확인
- 입력·출력·예시를 적는다
- assert로 예시가 맞는지 자동 확인
- print 대신 return 하는 함수가 테스트하기 쉽다

**하향식 설계 (분해)**

- 큰 작업을 이름 붙은 작은 작업으로 쪼갠다
- 각 함수는 한 가지 일만 (입력 → 처리 → 출력)
- main() 에서 작은 함수들을 순서대로 호출
- 컴퓨팅 사고력의 ‘분해’와 ‘추상화’

### 예제

**예제 1. 원·직사각형·삼각형 넓이** — 함수 여러 개 + 딕셔너리로 선택

```python
import math
def circle(r): return math.pi * r * r
def rect(w, h): return w * h
def tri(b, h): return b * h / 2

shapes = {'원': (circle, [3]), '직사각형': (rect, [4, 5]), '삼각형': (tri, [6, 4])}
for name, (f, args) in shapes.items():
    print(f'{name}: {f(*args):.2f}')
```

실행 결과:

```text
원: 28.27
직사각형: 20.00
삼각형: 12.00
```

**예제 2. 키워드 인자와 기본값** — 가정통신문 문구 만들기

```python
def notice(event, date, item='없음', place='운동장'):
    return f'{date} {event} (장소: {place}, 준비물: {item})'

print(notice('체육대회', '5/3'))
print(notice('현장체험', '6/12', item='도시락', place='과학관'))
```

실행 결과:

```text
5/3 체육대회 (장소: 운동장, 준비물: 없음)
6/12 현장체험 (장소: 과학관, 준비물: 도시락)
```

**예제 3. 하향식 설계: 성적 보고서** — 작은 함수들을 조합

```python
def average(xs): return sum(xs) / len(xs)
def grade(a): return 'A' if a >= 90 else 'B' if a >= 80 else 'C'
def report(name, xs):
    a = average(xs)
    return f'{name}: 평균 {a:.1f} ({grade(a)})'

def main():
    for n, xs in {'하늘': [92, 88], '바다': [75, 81]}.items():
        print(report(n, xs))

main()
```

실행 결과:

```text
하늘: 평균 90.0 (A)
바다: 평균 78.0 (C)
```

**예제 4. 함수도 값이다** — 함수를 리스트에 담아 차례로 호출

```python
def double(x): return x * 2
def square(x): return x * x
def neg(x): return -x

x = 3
for f in [double, square, neg]:
    x = f(x)
    print(f.__name__, '→', x)
```

실행 결과:

```text
double → 6
square → 36
neg → -36
```

### 문제와 해설

**문제 1.** 가변 인자로 여러 수를 받아 (최댓값, 최솟값, 평균)을 튜플로 돌려주는 stats(*nums)를 만들어라.

예시 답안:

```python
def stats(*nums):
    return max(nums), min(nums), sum(nums) / len(nums)

print(stats(4, 9, 2, 7))
```

실행 결과:

```text
(9, 2, 5.5)
```

**문제 2.** 기본값을 활용해 power(base, exp=2)를 만들고 power(5), power(2, 10), power(exp=3, base=4)를 호출하라.

예시 답안:

```python
def power(base, exp=2):
    return base ** exp

print(power(5), power(2, 10), power(exp=3, base=4))
```

실행 결과:

```text
25 1024 64
```

**문제 3.** docstring과 assert 테스트 3개를 포함한 is_leap(year) 함수를 작성하라.

예시 답안:

```python
def is_leap(year):
    """윤년이면 True. 예: is_leap(2024) → True"""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

assert is_leap(2024)
assert not is_leap(1900)
assert is_leap(2000)
print('모든 테스트 통과')
```

실행 결과:

```text
모든 테스트 통과
```

**문제 4.** ‘구구단 퀴즈’를 make_question(), check(answer, correct), main() 세 함수로 분해해 구현하라. (seed 4, 3문제, 입력 예: 정답, 오답, 정답) (입력 예시: 8 / 1 / 18)

예시 답안:

```python
import random
random.seed(4)
def make_question():
    a, b = random.randint(2, 9), random.randint(2, 9)
    return f'{a} × {b} = ', a * b

def check(answer, correct):
    return answer == correct

def main(n=3):
    score = 0
    for _ in range(n):
        q, c = make_question()
        if check(int(input(q)), c):
            score += 1
    print(f'{score}/{n}')

main()
```

실행 결과:

```text
5 × 6 = 8
3 × 8 = 1
9 × 4 = 18
0/3
```

**문제 5.** 문자열과 반복 횟수를 받아 꾸민 제목을 돌려주는 banner(text, ch='*', width=20)를 만들어라. (가운데 정렬)

예시 답안:

```python
def banner(text, ch='*', width=20):
    line = ch * width
    return f'{line}\n{text:^{width}}\n{line}'

print(banner('우리 반'))
print(banner('공지', ch='=', width=10))
```

실행 결과:

```text
********************
        우리 반        
********************
==========
    공지    
==========
```

**문제 6.** 리스트를 받아 원소마다 함수를 적용하는 my_map(f, xs)를 직접 만들고 len, str.upper에 적용하라.

예시 답안:

```python
def my_map(f, xs):
    return [f(x) for x in xs]

print(my_map(len, ['a', 'bcd', 'ef']))
print(my_map(str.upper, ['hi', 'py']))
```

실행 결과:

```text
[1, 3, 2]
['HI', 'PY']
```

### 교실로 연결하기

- 초등 수업 연계: ‘분해’와 ‘추상화’는 2022 개정 정보 교육과정의 핵심 개념이다. 큰 과제를 함수 이름으로 먼저 나누는 활동은 초등 프로젝트 수업 설계(차시 나누기)와도 닮았다.
- 과제: ‘시간표 도우미’를 하향식으로 설계: 함수 목록(이름·입력·출력·docstring)을 먼저 쓰고 구현.

---

## 14차시. 변수의 범위와 재귀 함수

교재: 1부 5장 03 전역 변수, 지역 변수 (pp.106–110) 심화

**학습 목표**

1. 지역·전역 변수의 범위(scope) 규칙을 정확히 설명한다
2. global 사용의 장단점을 판단한다
3. 재귀 함수로 팩토리얼·피보나치·하노이 탑을 해결한다

### 개념

**변수의 범위 (LEGB)**

- 함수 안에서 만든 변수 → 지역(Local)
- 함수 밖에서 만든 변수 → 전역(Global)
- 이름을 찾는 순서: 지역 → (감싸는 함수) → 전역 → 내장
- 지역에서 전역 이름에 대입하면 새 지역 변수가 생긴다

**global은 신중하게**

- global x : 함수 안에서 전역 x를 바꾸겠다는 선언
- 값의 변화가 여기저기서 일어나면 추적이 어렵다
- 대안: 매개변수로 받고 return 으로 돌려준다
- 전역 상수(바뀌지 않는 값)는 대문자 이름: MAX_SCORE

**재귀 함수**

- 함수가 자기 자신을 호출 → 작은 같은 문제로 줄이기
- 반드시 종료 조건(base case)이 있어야 한다
- n! = n × (n-1)!, 0! = 1
- 너무 깊으면 RecursionError (기본 약 1000단계)

### 예제

**예제 1. UnboundLocalError** — 전역 변수를 읽고 바꾸려 하면?

```python
score = 10
def bonus():
    score = score + 5
    return score

bonus()
```

실행 결과:

```text
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

**예제 2. 재귀 호출 따라가기** — 들여쓰기로 호출 깊이 시각화

```python
def countdown(n, depth=0):
    print('  ' * depth + f'countdown({n})')
    if n == 0:
        print('  ' * depth + '발사!')
        return
    countdown(n - 1, depth + 1)

countdown(3)
```

실행 결과:

```text
countdown(3)
  countdown(2)
    countdown(1)
      countdown(0)
      발사!
```

**예제 3. 하노이 탑** — 원판 n개 = (n-1)개 옮기기 + 1개 + (n-1)개

```python
def hanoi(n, a, b, c):
    if n == 1:
        print(f'{a} → {c}')
        return 1
    m = hanoi(n - 1, a, c, b)
    print(f'{a} → {c}')
    return m + 1 + hanoi(n - 1, b, a, c)

print('이동 횟수:', hanoi(3, 'A', 'B', 'C'))
```

실행 결과:

```text
A → C
A → B
C → B
A → C
B → A
B → C
A → C
이동 횟수: 7
```

**예제 4. 재귀 vs 반복: 피보나치** — 같은 계산을 반복하는 재귀는 느리다

```python
calls = 0
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(20), '호출 수:', calls)
a, b = 0, 1
for _ in range(20):
    a, b = b, a + b
print(a, '반복 20번')
```

실행 결과:

```text
6765 호출 수: 21891
6765 반복 20번
```

### 문제와 해설

**문제 1.** 다음 코드의 출력을 예측하라. a=1 / def f(): a=2; def g(): print(a) … 단, g는 f 안에서 정의되어 호출된다.

예시 답안:

```python
a = 1
def f():
    a = 2
    def g():
        print(a)   # 감싸는 함수 f의 a
    g()

f()
print(a)
```

실행 결과:

```text
2
1
```

**문제 2.** global을 쓰지 않고, 매개변수와 return만으로 ‘방문자 수 세기’를 다시 작성하라.

예시 답안:

```python
def visit(count):
    return count + 1

visitors = 0
for _ in range(3):
    visitors = visit(visitors)
print(visitors)
```

실행 결과:

```text
3
```

**문제 3.** 1부터 n까지의 합을 재귀 함수 rsum(n)으로 구하라. (rsum(100))

예시 답안:

```python
def rsum(n):
    if n == 1:
        return 1
    return n + rsum(n - 1)

print(rsum(100))
```

실행 결과:

```text
5050
```

**문제 4.** 문자열을 뒤집는 재귀 함수 rev(s)를 만들어라. (첫 글자를 맨 뒤로)

예시 답안:

```python
def rev(s):
    if len(s) <= 1:
        return s
    return rev(s[1:]) + s[0]

print(rev('파이썬 교실'))
```

실행 결과:

```text
실교 썬이파
```

**문제 5.** 하노이 탑의 이동 횟수를 n=1~10에 대해 구하고 2ⁿ−1과 같은지 확인하라. (출력 없이 횟수만 세는 함수)

예시 답안:

```python
def moves(n):
    return 1 if n == 1 else 2 * moves(n - 1) + 1

print([(n, moves(n), 2 ** n - 1) for n in range(1, 11)])
```

실행 결과:

```text
[(1, 1, 1), (2, 3, 3), (3, 7, 7), (4, 15, 15), (5, 31, 31), (6, 63, 63), (7, 127, 127), (8, 255, 255), (9, 511, 511), (10, 1023, 1023)]
```

**문제 6.** 리스트 안의 리스트까지 모두 더하는 재귀 함수 deep_sum을 만들어라. [1, [2, 3], [4, [5, 6]]]

예시 답안:

```python
def deep_sum(x):
    if isinstance(x, list):
        return sum(deep_sum(e) for e in x)
    return x

print(deep_sum([1, [2, 3], [4, [5, 6]]]))
```

실행 결과:

```text
21
```

### 교실로 연결하기

- 초등 수업 연계: 하노이 탑은 초등 교실의 대표적 놀이 교구다. 원판 3~4개를 직접 옮겨 보고 규칙(2ⁿ−1)을 발견한 뒤 재귀 코드로 확인하는 ‘놀이 → 규칙 → 코드’ 흐름의 수업을 설계해 보자.
- 과제: 하노이 탑 언플러그드 활동지 + 재귀 코드 + 이동 횟수 규칙 설명을 묶은 1차시 수업 지도안 초안.

---

## 15차시. 종합 프로젝트 I: 교실 업무 자동화

교재: 1부 2–5장 종합

**학습 목표**

1. 자료형·조건·반복·함수를 통합해 실용 프로그램을 만든다
2. CSV 형식 문자열로 표 자료를 읽고 처리한다
3. 성적·출결·모둠 편성 기능을 모듈식으로 구현한다

### 개념

**CSV 자료 다루기**

- CSV: 쉼표로 구분한 표 자료 (엑셀에서 저장 가능)
- 줄 단위 split('\n') → 칸 단위 split(',')
- 첫 줄은 제목(헤더) → zip으로 딕셔너리 만들기
- 코랩에서는 open('파일.csv')로 실제 파일도 읽을 수 있다

**프로젝트 구조**

- load(): 자료 읽기 → 리스트/딕셔너리
- 기능 함수: average, rank, absent_report, make_groups
- menu(): while True 메뉴 + 입력 검증
- 기능별로 테스트 후 합치기 (통합)

**모둠 편성 알고리즘**

- 무작위: shuffle 후 k명씩 자르기
- 균형: 점수순 정렬 후 ‘지그재그’로 배정
- 지그재그: 1→2→3→3→2→1 모둠 순서로
- 모둠 평균이 비슷해지는지 확인

### 예제

**예제 1. CSV 성적 자료 읽기** — 숫자 칸은 int로 변환

```python
CSV = '''이름,국어,수학,과학
하늘,90,85,77
바다,72,95,88
별,64,70,99'''

def load(text):
    rows = [l.split(',') for l in text.strip().split('\n')]
    head = rows[0]
    return [{h: (v if h == '이름' else int(v)) for h, v in zip(head, r)} for r in rows[1:]]
data = load(CSV)
print(data[0])
```

실행 결과:

```text
{'이름': '하늘', '국어': 90, '수학': 85, '과학': 77}
```

**예제 2. 순위표 만들기** — 평균 기준 정렬 + 동점 처리 생략

```python
data = [{'이름': '하늘', '국어': 90, '수학': 85},
        {'이름': '바다', '국어': 72, '수학': 95},
        {'이름': '별', '국어': 64, '수학': 70}]
def avg(s): return (s['국어'] + s['수학']) / 2
for i, s in enumerate(sorted(data, key=avg, reverse=True), 1):
    print(f"{i}위 {s['이름']:<3} {avg(s):.1f}")
```

실행 결과:

```text
1위 하늘  87.5
2위 바다  83.5
3위 별   67.0
```

**예제 3. 출결 요약** — 날짜별 결석자 명단으로 개인별 결석 일수

```python
absent = {'12/01': ['바다'], '12/02': [], '12/03': ['바다', '별'], '12/04': ['달']}
count = {}
for day, names in absent.items():
    for n in names:
        count[n] = count.get(n, 0) + 1
for n, c in sorted(count.items(), key=lambda x: -x[1]):
    print(n, c, '일')
```

실행 결과:

```text
바다 2 일
별 1 일
달 1 일
```

**예제 4. 균형 모둠 편성** — 점수순 지그재그 배정

```python
kids = {'가': 95, '나': 88, '다': 82, '라': 77, '마': 70, '바': 64}
ranked = sorted(kids, key=kids.get, reverse=True)
groups = {1: [], 2: [], 3: []}
for i, name in enumerate(ranked):
    r, c = divmod(i, 3)
    g = c + 1 if r % 2 == 0 else 3 - c
    groups[g].append(name)
for g, m in groups.items():
    print(g, m, sum(kids[x] for x in m) / len(m))
```

실행 결과:

```text
1 ['가', '바'] 79.5
2 ['나', '마'] 79.0
3 ['다', '라'] 79.5
```

### 문제와 해설

**문제 1.** CSV 문자열 '이름,키\n하늘,138\n바다,129\n별,145'을 읽어 키 평균과 가장 큰 학생을 출력하라.

예시 답안:

```python
text = '이름,키\n하늘,138\n바다,129\n별,145'
rows = [l.split(',') for l in text.split('\n')[1:]]
h = {n: int(k) for n, k in rows}
print(sum(h.values()) / len(h), max(h, key=h.get))
```

실행 결과:

```text
137.33333333333334 별
```

**문제 2.** 학생별 국·수·과 점수 딕셔너리에서 과목별 최고점 학생을 구하라.

예시 답안:

```python
data = {'하늘': [90, 85, 77], '바다': [72, 95, 88], '별': [64, 70, 99]}
for i, sub in enumerate(['국어', '수학', '과학']):
    best = max(data, key=lambda n: data[n][i])
    print(sub, best, data[best][i])
```

실행 결과:

```text
국어 하늘 90
수학 바다 95
과학 별 99
```

**문제 3.** 결석 3일 이상인 학생에게 보낼 안내 문구를 함수로 만들어라. (예: ‘바다 학생은 이번 달 3일 결석했습니다.’)

예시 답안:

```python
def notice(count, limit=3):
    return [f'{n} 학생은 이번 달 {c}일 결석했습니다.' for n, c in count.items() if c >= limit]

print(notice({'바다': 3, '별': 1, '달': 4}))
```

실행 결과:

```text
['바다 학생은 이번 달 3일 결석했습니다.', '달 학생은 이번 달 4일 결석했습니다.']
```

**문제 4.** 학생 10명(1~10번)을 seed 7로 무작위 섞어 4명·3명·3명 모둠으로 나눠라.

예시 답안:

```python
import random
random.seed(7)
kids = list(range(1, 11))
random.shuffle(kids)
print(kids[:4], kids[4:7], kids[7:])
```

실행 결과:

```text
[9, 4, 2, 5] [8, 1, 10] [7, 3, 6]
```

**문제 5.** 점수 딕셔너리를 받아 ‘이름: ■■■■ 점수’ 형태의 막대 그래프 문자열 리스트를 돌려주는 함수를 만들어라. (■ 1개 = 10점)

예시 답안:

```python
def bar_chart(scores):
    return [f'{n:<3}: ' + '■' * (s // 10) + f' {s}' for n, s in scores.items()]

for line in bar_chart({'하늘': 90, '바다': 72, '별': 64}):
    print(line)
```

실행 결과:

```text
하늘 : ■■■■■■■■■ 90
바다 : ■■■■■■■ 72
별  : ■■■■■■ 64
```

**문제 6.** 메뉴(1 성적표, 2 결석 요약, 0 종료)를 while True로 구성한 업무 도우미의 뼈대를 만들어라. (입력 예: 1, 2, 9, 0) (입력 예시: 1 / 2 / 9 / 0)

예시 답안:

```python
def score_report():
    print('[성적표 출력]')

def absent_report():
    print('[결석 요약 출력]')

while True:
    m = input('메뉴(1/2/0): ')
    if m == '1':
        score_report()
    elif m == '2':
        absent_report()
    elif m == '0':
        print('종료')
        break
    else:
        print('잘못된 메뉴')
```

실행 결과:

```text
메뉴(1/2/0): 1
[성적표 출력]
메뉴(1/2/0): 2
[결석 요약 출력]
메뉴(1/2/0): 9
잘못된 메뉴
메뉴(1/2/0): 0
종료
```

### 교실로 연결하기

- 초등 수업 연계: 실제 학급 자료를 다룰 때는 개인정보 보호가 최우선이다. 수업·과제에서는 반드시 가상 자료를 쓰고, 실제 자료 처리 시 학교 지침을 따르도록 지도한다.
- 과제: 프로젝트 I 제출: 가상 학급 CSV + 성적·출결·모둠 기능 3개 이상 + 테스트 결과.

---

## 16차시. 종합 프로젝트 II: 초등 학습용 프로그램 발표

교재: 1부 전체 종합

**학습 목표**

1. 초등 교과와 연계한 학습용 프로그램을 완성해 발표한다
2. 코드 리뷰와 루브릭으로 동료 프로그램을 평가한다
3. 프로그래밍을 활용한 수업 지도안을 작성한다

### 개념

**프로젝트 요구사항**

- 교과·단원 1개 선택 (수학·국어·영어·과학·사회 등)
- 함수 4개 이상, 리스트·딕셔너리, 반복·조건, 예외 처리 포함
- 초등학생 눈높이의 안내 문구와 피드백
- 발표 10분: 단원 → 시연 → 코드 구조 → 수업 활용 → 한계

**평가 루브릭**

- 기능 완성도(25): 요구 문법 사용, 오류 없는 동작
- 견고성(15): 잘못된 입력에도 멈추지 않음
- 교육적 타당성(25): 성취기준·학습자 수준에 적합
- 코드 품질(20) + 발표·지도안(15)

**코드 리뷰 체크리스트**

- 함수 이름만 보고 역할을 알 수 있는가?
- 같은 코드가 반복되지 않는가? (함수로 묶기)
- 경계값·잘못된 입력 테스트를 했는가?
- 학생이 틀렸을 때 다음 행동을 안내하는가?

### 예제

**예제 1. 끝말잇기 판정기** — 국어: 앞 낱말의 끝 글자로 시작하는지 검사

```python
def valid_chain(words):
    for prev, cur in zip(words, words[1:]):
        if prev[-1] != cur[0]:
            return f'실패: {prev} → {cur}'
    return '성공!'

print(valid_chain(['기차', '차표', '표범', '범고래']))
print(valid_chain(['사과', '과일', '자두']))
```

실행 결과:

```text
성공!
실패: 과일 → 자두
```

**예제 2. 받아올림 덧셈 학습기** — 수학: 자리별 계산 과정을 보여 주기

```python
def show_add(a, b):
    carry, digits = 0, []
    while a or b or carry:
        s = a % 10 + b % 10 + carry
        digits.append(s % 10)
        print(f'{a % 10} + {b % 10} + 올림 {carry} = {s}')
        carry = s // 10
        a, b = a // 10, b // 10
    return int(''.join(map(str, digits[::-1])))

print('답:', show_add(478, 365))
```

실행 결과:

```text
8 + 5 + 올림 0 = 13
7 + 6 + 올림 1 = 14
4 + 3 + 올림 1 = 8
답: 843
```

**예제 3. 영어 단어 플래시카드** — 영어: 틀린 단어만 다시 묻기 (예시 입력: 사과, 고양이, 포도, 개) (입력 예시: 사과 / 고양이 / 포도 / 개)

```python
cards = {'apple': '사과', 'dog': '개', 'grape': '포도'}
queue = list(cards)
while queue:
    w = queue.pop(0)
    if input(f'{w}? ') != cards[w]:
        print('  다시!')
        queue.append(w)
print('모두 맞혔어요!')
```

실행 결과:

```text
apple? 사과
dog? 고양이
  다시!
grape? 포도
dog? 개
모두 맞혔어요!
```

**예제 4. 생태계 먹이 사슬 퀴즈** — 과학: 딕셔너리로 관계 표현

```python
eats = {'메뚜기': '풀', '개구리': '메뚜기', '뱀': '개구리', '매': '뱀'}
def chain(top):
    path = [top]
    while path[-1] in eats:
        path.append(eats[path[-1]])
    return ' → '.join(path[::-1])

print(chain('매'))
```

실행 결과:

```text
풀 → 메뚜기 → 개구리 → 뱀 → 매
```

### 문제와 해설

**문제 1.** [주제 A] 세 자리 수 뺄셈의 받아내림 과정을 자리별로 보여 주는 함수 show_sub(a, b)를 만들어라. (a ≥ b, 523 − 278)

예시 답안:

```python
def show_sub(a, b):
    borrow, digits = 0, []
    for place in ['일', '십', '백']:
        x, y = a % 10 - borrow, b % 10
        borrow = 1 if x < y else 0
        d = x + 10 * borrow - y
        print(f'{place}의 자리: {x + 10 * borrow} - {y} = {d}')
        digits.append(d)
        a, b = a // 10, b // 10
    return int(''.join(map(str, digits[::-1])))

print(show_sub(523, 278))
```

실행 결과:

```text
일의 자리: 13 - 8 = 5
십의 자리: 11 - 7 = 4
백의 자리: 4 - 2 = 2
245
```

**문제 2.** [주제 B] 낱말 리스트를 받아 가나다순 정렬, 글자 수별 분류(딕셔너리)를 하는 ‘낱말 정리기’를 만들어라.

예시 답안:

```python
def organize(words):
    by_len = {}
    for w in sorted(words):
        by_len.setdefault(len(w), []).append(w)
    return sorted(words), by_len

print(organize(['나비', '사과', '코끼리', '가방', '토끼', '무지개']))
```

실행 결과:

```text
(['가방', '나비', '무지개', '사과', '코끼리', '토끼'], {2: ['가방', '나비', '사과', '토끼'], 3: ['무지개', '코끼리']})
```

**문제 3.** [주제 C] 시계 읽기 퀴즈: 시·분을 무작위로 만들어 ‘오전/오후 ○시 ○분’ 문장으로 바꾸는 함수를 만들어라. (seed 2, 3문제)

예시 답안:

```python
import random
random.seed(2)
def to_korean(h, m):
    ampm = '오전' if h < 12 else '오후'
    h12 = h % 12 or 12
    return f'{ampm} {h12}시 {m}분'

for _ in range(3):
    h, m = random.randint(0, 23), random.choice(range(0, 60, 5))
    print(f'{h:02d}:{m:02d} →', to_korean(h, m))
```

실행 결과:

```text
01:05 → 오전 1시 5분
02:25 → 오전 2시 25분
05:55 → 오전 5시 55분
```

**문제 4.** [주제 D] 사회: 지역별 인구 딕셔너리(가상)로 인구가 많은 순 정렬과 전체 대비 비율(%)을 출력하라.

예시 답안:

```python
pop = {'가동': 32000, '나동': 18500, '다동': 41200, '라동': 9800}
total = sum(pop.values())
for name, p in sorted(pop.items(), key=lambda x: -x[1]):
    print(f'{name} {p:>7,}명 {p / total * 100:5.1f}%')
```

실행 결과:

```text
다동  41,200명  40.6%
가동  32,000명  31.5%
나동  18,500명  18.2%
라동   9,800명   9.7%
```

### 교실로 연결하기

- 초등 수업 연계: 과정을 마치며: 프로그래밍은 목적이 아니라 학생의 사고를 드러내고 확장하는 도구다. 완성한 프로그램을 ‘교사 포트폴리오’로 정리하고 교육실습에서 실제로 활용해 보자.
- 과제: 최종 제출: 코랩 노트(코드·설명·테스트) + 1차시 수업 지도안 + 발표 슬라이드 + 동료 평가 결과 반영 보고.
