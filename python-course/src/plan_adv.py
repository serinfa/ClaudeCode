# -*- coding: utf-8 -*-
"""심화과정 차시 구성표.

심화과정은 16차시를 유지하면서 교재 1부(1–11번 원래 차시)를 7차시로 합치고,
남은 차시에 함수 · 라이브러리 · 클래스 · 윈도우 창(tkinter) · 앱 만들기를 넣었다.

원래 차시 내용(content_adv.py, extra_adv.py, extra2_adv.py, grammar_adv.py)은 그대로 두고
여기서 어느 원래 차시의 어느 개념·예제·문제를 새 차시에 넣을지 고른다.

  ("old", 원래 차시, 번호)   번호: 개념은 1부터, 예제·문제는 0부터
  dict(...)                새로 쓴 개념·예제·문제 (new_adv.py)
"""

def old(no, *idx):
    return [("old", no, i) for i in idx]


# 새 차시 번호 → 구성
PLAN = {
    1: dict(title="출력과 문자열 심화", book="1부 1장 파이썬 설치, 2장 01 문자 (pp.33–37) 심화",
            goals=["에러 메시지를 읽고 에러의 종류를 구별한다",
                   "print()의 sep·end와 f-문자열 서식으로 보기 좋은 출력을 만든다",
                   "문자열 메서드로 글자를 나누고, 바꾸고, 잇는다"],
            concepts=old(1, 2, 3) + old(2, 1, 2),
            examples=old(1, 1, 2, 4, 5, 7) + old(2, 0, 1, 2, 4, 7),
            problems=old(1, 1, 2, 4, 5, 6) + old(2, 0, 1, 3, 6, 7),
            terms=[1, 2],
            hw="영수증 출력 프로그램을 확장하고(할인·합계 줄 추가), 문장을 넣으면 단어 수·가장 긴 단어·회문 여부를 알려 주는 문장 분석기를 만든다."),
    2: dict(title="숫자와 변수 심화: 진법, 오차, 참조", book="1부 2장 02 숫자, 03 변수 (pp.38–44) 심화",
            goals=["2진법·16진법과 실수 오차를 이해하고 정확하게 계산한다",
                   "변수가 값을 가리키는 이름표(참조)임을 이해한다",
                   "튜플 언패킹과 한 줄 여러 값 입력을 사용한다"],
            concepts=old(3, 2, 3) + old(4, 1, 2),
            examples=old(3, 0, 2, 4, 5, 6) + old(4, 0, 1, 2, 4, 5),
            problems=old(3, 0, 1, 3, 6, 7) + old(4, 0, 2, 3, 4, 8),
            terms=[3, 4],
            hw="16진수 색상 코드 변환기와, 한 줄로 입력받은 점수들의 합계·평균·최고점을 보여 주는 프로그램을 만든다."),
    3: dict(same=5),
    4: dict(same=6),
    5: dict(title="조건문과 예외 처리", book="1부 3장 조건문 (pp.54–71) 심화",
            goals=["elif의 순서와 경계값을 고려해 조건문을 설계한다",
                   "assert로 함수를 테스트한다",
                   "try ~ except로 잘못된 입력에도 멈추지 않는 프로그램을 만든다"],
            concepts=old(7, 2, 3) + old(8, 1, 2),
            examples=old(7, 0, 2, 3, 5, 6) + old(8, 0, 1, 2, 4, 5),
            problems=old(7, 0, 1, 2, 3, 6) + old(8, 0, 1, 3, 5, 6),
            terms=[7, 8],
            hw="잘못된 입력을 모두 안내하는 요금 계산기(나이·요일별 요금)를 만들고 경계값 테스트를 assert로 작성한다."),
    6: dict(title="반복문 심화: for와 while", book="1부 4장 01 for, 02 while (pp.74–86) 심화",
            goals=["enumerate·zip과 누적 패턴으로 자료를 처리한다",
                   "while의 세 요소(초기값·조건·변화)를 갖춰 반복을 설계한다",
                   "센티넬과 while True로 끝나는 시점을 정한다"],
            concepts=old(9, 1, 2) + old(10, 1, 2),
            examples=old(9, 0, 1, 2, 4, 5) + old(10, 0, 1, 4, 5, 7),
            problems=old(9, 0, 1, 2, 3, 8) + old(10, 0, 1, 2, 3, 7),
            terms=[9, 10],
            hw="복리 저축 시뮬레이션을 확장해 목표 금액에 도달하는 해와 해마다 잔액 표를 출력한다."),
    7: dict(same=11),
    8: dict(same=13, title="함수 I: 사용자 정의 함수와 설계"),
    9: dict(title="함수 II: 변수 범위, 재귀, 람다", book="1부 5장 01 내장 함수, 03 지역 변수·전역 변수 (pp.93–110) 심화",
            goals=["지역 변수와 전역 변수의 범위를 구별한다",
                   "재귀 함수로 문제를 작은 문제로 나누어 푼다",
                   "lambda·map·filter·key로 함수를 값처럼 넘긴다"],
            concepts=old(14, 1, 3) + old(12, 1, 2),
            examples=old(14, 0, 1, 2, 3, 4, 5) + old(12, 0, 1, 4),
            problems=old(14, 1, 2, 3, 5, 8) + old(12, 0, 1, 2, 5, 6),
            terms=[14, 12],
            hw="재귀로 폴더 구조(중첩 리스트) 안 파일 수 세기, 학생 목록을 여러 기준으로 정렬하는 함수를 만든다."),
}
# 10–16차시는 new_adv.py에서 정한다 (원래 차시 일부를 함께 쓴다)


def _new_plan():
    from new_adv_lib import S10, S11
    from new_adv_oop import S12, S13
    from new_adv_gui import S14, S15, S16
    return {10: S10, 11: S11, 12: S12, 13: S13, 14: S14, 15: S15, 16: S16}


def assemble(old_sessions, old_terms, old_gram):
    """원래 차시 자료로 새 16차시를 만든다. → (S, TERMS, GRAM)"""
    import copy
    olds = {s["no"]: s for s in old_sessions}
    plan = {**PLAN, **_new_plan()}
    S, TERMS, GRAM = [], {}, {}
    for no in range(1, 17):
        spec = dict(plan[no])
        if "same" in spec:
            src = olds[spec.pop("same")]
            s = copy.deepcopy(src)
            s.update(spec)
            s["no"] = no
            for ci in range(1, len(s["concepts"]) + 1):
                g = old_gram.get(f"a{src['no']:02d}-c{ci}")
                if g:
                    GRAM[f"a{no:02d}-c{ci}"] = g
            TERMS[no] = list(old_terms.get(src["no"], []))
            S.append(s)
            continue
        concepts = []
        for ci, item in enumerate(spec["concepts"], 1):
            if isinstance(item, tuple):
                _, ono, oci = item
                c = copy.deepcopy(olds[ono]["concepts"][oci - 1])
                g = old_gram.get(f"a{ono:02d}-c{oci}")
            else:
                c = dict(item)
                g = c.pop("gram", None)
            if g:
                GRAM[f"a{no:02d}-c{ci}"] = g
            concepts.append(c)

        def pick(kind):
            out = []
            for item in spec[kind]:
                if isinstance(item, tuple):
                    _, ono, i = item
                    out.append(copy.deepcopy(olds[ono][kind][i]))
                else:
                    out.append(dict(item))
            return out

        terms = []
        for t in spec.get("terms", []):
            terms += old_terms.get(t, []) if isinstance(t, int) else [t]
        TERMS[no] = terms
        S.append(dict(no=no, title=spec["title"], book=spec["book"], goals=spec["goals"],
                      concepts=concepts, examples=pick("examples"), problems=pick("problems"),
                      hw=spec["hw"], link=""))
    return S, TERMS, GRAM
