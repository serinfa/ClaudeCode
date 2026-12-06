# -*- coding: utf-8 -*-
"""심화과정 추가 예제 (차시마다 2개)."""

X = {
    1: [
        dict(title="표 모양으로 맞춰 출력", desc="f-문자열의 :<(왼쪽 맞춤)과 :>(오른쪽 맞춤)으로 칸을 맞춘다",
             code="for name, score in [('하늘', 95), ('바다', 8), ('별', 100)]:\n    print(f'{name:<4}|{score:>5}점')"),
        dict(title="진행 막대 출력", desc="문자열 반복과 너비 지정으로 진행 상황을 그린다",
             code="for p in range(0, 101, 25):\n    bar = '#' * (p // 5)\n    print(f'[{bar:<20}] {p:3}%')"),
    ],
    2: [
        dict(title="단어 빈도 세기", desc="split()으로 나눈 리스트에서 count()로 센다",
             code="text = '사과 배 사과 귤 배 사과'\nwords = text.split()\nfor w in ['사과', '배', '귤']:\n    print(w, words.count(w))"),
        dict(title="제목 형식 바꾸기", desc="공백 정리 → 단어마다 첫 글자 대문자 → 하이픈 연결",
             code="title = '  python  is   FUN '\nwords = title.split()\nprint(' '.join(w.capitalize() for w in words))\nprint('-'.join(words).lower())"),
    ],
    3: [
        dict(title="2진수 덧셈 확인", desc="int(문자열, 2)로 10진수로 바꿔 더하고 bin()으로 되돌린다",
             code="a, b = '1011', '110'\ns = int(a, 2) + int(b, 2)\nprint(int(a, 2), '+', int(b, 2), '=', s)\nprint('2진수:', bin(s)[2:])"),
        dict(title="돈 계산은 정수로", desc="실수 오차를 피하려면 가장 작은 단위의 정수로 계산한다",
             code="price = 0.1 + 0.2\nprint(price == 0.3)\nprint(round(price, 2) == 0.3)\ncents = 10 + 20\nprint(cents == 30, cents / 100)"),
    ],
    4: [
        dict(title="한 줄에 여러 점수 입력", desc="split() + map(int, …)으로 한 번에 숫자 리스트를 만든다 (입력 예시: 80 95 72 88)",
             code="nums = list(map(int, input('점수들: ').split()))\nprint('개수:', len(nums), '평균:', sum(nums) / len(nums))",
             inputs=["80 95 72 88"]),
        dict(title="리스트 복사 세 가지", desc="b = a 는 같은 리스트, copy()와 [:]는 새 리스트",
             code="a = [1, 2, 3]\nb = a\nc = a.copy()\nd = a[:]\na.append(4)\nprint(b, c, d)"),
    ],
    5: [
        dict(title="행과 열 바꾸기 (전치)", desc="중첩 컴프리헨션으로 2×3 표를 3×2로 바꾼다",
             code="m = [[1, 2, 3], [4, 5, 6]]\nt = [[row[i] for row in m] for i in range(3)]\nprint(t)"),
        dict(title="빙고판 만들기", desc="2차원 컴프리헨션으로 5×5 판을 만들고 대각선을 꺼낸다",
             code="board = [[r * 5 + c + 1 for c in range(5)] for r in range(5)]\nfor row in board:\n    print(' '.join(f'{x:2}' for x in row))\nprint('대각선:', [board[i][i] for i in range(5)])"),
    ],
    6: [
        dict(title="글자 수 세기 사전", desc="get(키, 0) + 1 패턴으로 등장 횟수를 센다",
             code="word = 'banana'\ncnt = {}\nfor ch in word:\n    cnt[ch] = cnt.get(ch, 0) + 1\nprint(cnt)"),
        dict(title="두 모둠의 취미 비교", desc="집합의 교집합(&)·합집합(|)·차집합(-)",
             code="a = {'축구', '독서', '게임', '그림'}\nb = {'독서', '음악', '그림'}\nprint('둘 다:', sorted(a & b))\nprint('전체:', sorted(a | b))\nprint('a만:', sorted(a - b))"),
    ],
    7: [
        dict(title="삼각형 판별", desc="정렬해 두면 조건이 단순해진다. 여러 입력으로 테스트",
             code="def triangle(a, b, c):\n    a, b, c = sorted([a, b, c])\n    if a + b <= c:\n        return '삼각형 아님'\n    if a == c:\n        return '정삼각형'\n    if a == b or b == c:\n        return '이등변삼각형'\n    return '일반 삼각형'\n\nfor t in [(3, 3, 3), (3, 4, 5), (2, 2, 3), (1, 2, 5)]:\n    print(t, triangle(*t))"),
        dict(title="BMI 판정표", desc="경계값을 포함한 여러 자료로 if-elif를 검사한다",
             code="for h, w in [(150, 40), (160, 70), (170, 60)]:\n    bmi = w / (h / 100) ** 2\n    if bmi < 18.5:\n        state = '저체중'\n    elif bmi < 23:\n        state = '정상'\n    else:\n        state = '과체중'\n    print(f'{h}cm {w}kg → BMI {bmi:.1f} {state}')"),
    ],
    8: [
        dict(title="숫자만 골라 더하기", desc="int()가 실패하는 값은 except로 건너뛴다",
             code="data = ['10', '7', '다섯', '3.5', '20']\ntotal = 0\nfor x in data:\n    try:\n        total += int(x)\n    except ValueError:\n        print('건너뜀:', x)\nprint('합계:', total)"),
        dict(title="없는 키 처리 두 가지", desc="try-except KeyError와 get(키, 기본값)",
             code="stock = {'연필': 12, '지우개': 5}\ntry:\n    print(stock['자'])\nexcept KeyError as e:\n    print('없는 물품:', e)\nprint('자 재고:', stock.get('자', 0))"),
    ],
    9: [
        dict(title="zip으로 성적표 합치기", desc="같은 위치의 이름·국어·수학을 묶어 한 번에 순회한다",
             code="names = ['하늘', '바다', '별']\nkor = [90, 78, 64]\nmat = [85, 92, 70]\nfor n, k, m in zip(names, kor, mat):\n    print(f'{n}: 합 {k + m}, 평균 {(k + m) / 2}')"),
        dict(title="누적 합 리스트", desc="누적 변수를 더하면서 그때그때 리스트에 기록한다",
             code="sales = [3, 5, 2, 8, 4]\nacc, run = [], 0\nfor s in sales:\n    run += s\n    acc.append(run)\nprint(acc)"),
    ],
    10: [
        dict(title="복리 저축 시뮬레이션", desc="연 5% 이자로 10만 원이 15만 원이 되려면 몇 년?",
             code="money, year = 100000, 0\nwhile money < 150000:\n    money = int(money * 1.05)\n    year += 1\nprint(year, '년 후', money, '원')"),
        dict(title="콜라츠 추측", desc="짝수면 2로 나누고 홀수면 3배 더하기 1 — 언젠가 1이 될까?",
             code="n, steps = 27, 0\nwhile n != 1:\n    n = n // 2 if n % 2 == 0 else 3 * n + 1\n    steps += 1\nprint('27이 1이 되기까지', steps, '단계')"),
    ],
    11: [
        dict(title="버블 정렬 한 단계씩", desc="이웃한 두 수를 비교해 큰 수를 뒤로 보낸다",
             code="a = [5, 3, 8, 1]\nfor i in range(len(a) - 1):\n    for j in range(len(a) - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n    print(f'{i + 1}회전: {a}')"),
        dict(title="최댓값 위치 직접 찾기", desc="max()를 쓰지 않고 위치(인덱스)를 기억하며 찾는다",
             code="h = [132, 141, 128, 145, 139]\nbest = 0\nfor i in range(1, len(h)):\n    if h[i] > h[best]:\n        best = i\nprint('가장 큰 키:', h[best], '위치:', best)"),
    ],
    12: [
        dict(title="단어 길이순 정렬", desc="key=len으로 비교 기준을 바꾼다",
             code="words = ['사과', '바나나', '키위', '파인애플', '배']\nprint(sorted(words, key=len))\nprint(max(words, key=len), min(words, key=len))"),
        dict(title="한 주의 날짜와 요일", desc="timedelta로 날짜를 하루씩 더하고 weekday()로 요일을 구한다",
             code="from datetime import date, timedelta\nd = date(2026, 3, 2)\nfor i in range(5):\n    day = d + timedelta(days=i)\n    print(day, '월화수목금토일'[day.weekday()])"),
    ],
    13: [
        dict(title="가변 인자 평균 함수", desc="*nums로 개수에 상관없이 받고, 빈 경우도 처리한다",
             code="def avg(*nums):\n    return sum(nums) / len(nums) if nums else 0\n\nprint(avg(90, 80), avg(70, 85, 100), avg())"),
        dict(title="함수를 값처럼 넘기기", desc="같은 함수를 map()과 컴프리헨션에 각각 넘긴다",
             code="def to_grade(s):\n    return 'A' if s >= 90 else 'B' if s >= 80 else 'C'\n\nscores = [95, 83, 71]\nprint(list(map(to_grade, scores)))\nprint([to_grade(s) for s in scores])"),
    ],
    14: [
        dict(title="재귀로 자릿수 합", desc="끝자리 + 나머지 자릿수의 합",
             code="def digit_sum(n):\n    if n < 10:\n        return n\n    return n % 10 + digit_sum(n // 10)\n\nprint(digit_sum(2026), digit_sum(98765))"),
        dict(title="재귀로 거듭제곱", desc="aⁿ = a × aⁿ⁻¹, a⁰ = 1",
             code="def power(a, n):\n    if n == 0:\n        return 1\n    return a * power(a, n - 1)\n\nprint(power(2, 10), power(3, 4))"),
    ],
    15: [
        dict(title="과제 미제출자 명단", desc="명단과 제출 집합을 비교해 빠진 학생을 찾는다",
             code="names = ['하늘', '바다', '별', '달', '산']\nsubmitted = {'바다', '달'}\nmissing = [n for n in names if n not in submitted]\nprint(f'미제출 {len(missing)}명:', ', '.join(missing))"),
        dict(title="급식 잔반 통계", desc="평균, 가장 많은 날, 평균을 넘은 날을 구한다",
             code="waste = {'월': 12.5, '화': 8.0, '수': 15.2, '목': 9.8, '금': 11.0}\navg = sum(waste.values()) / len(waste)\nworst = max(waste, key=waste.get)\nprint(f'평균 {avg:.1f}kg, 최다 {worst}요일 {waste[worst]}kg')\nprint('평균 초과:', [d for d, w in waste.items() if w > avg])"),
    ],
    16: [
        dict(title="분수 크기 비교 학습기", desc="Fraction으로 두 분수를 비교하고 차이를 기약분수로 보여 준다",
             code="from fractions import Fraction\na, b = Fraction(2, 3), Fraction(3, 5)\nif a > b:\n    print(f'{a} > {b}')\nelif a < b:\n    print(f'{a} < {b}')\nelse:\n    print(f'{a} = {b}')\nprint('차이:', abs(a - b))"),
        dict(title="시각 읽기 연습", desc="자정부터 지난 분을 시각으로 바꾼다 (:02d로 두 자리 맞춤)",
             code="for m in [75, 130, 605]:\n    h, mm = divmod(m, 60)\n    print(f'자정부터 {m}분 → {h}시 {mm:02d}분')"),
    ],
}


# 추가 예제 2 (extra2_adv.py)
from extra2_adv import X2 as _X2  # noqa: E402
for _k, _v in _X2.items():
    X[_k] = X.get(_k, []) + _v
