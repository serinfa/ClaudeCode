/**
 * 캔위성 캠프 효과 연구 — 사전·사후 구글 폼 자동 생성
 *
 * 사용법
 *  1. https://script.google.com 에서 [새 프로젝트]를 만듭니다.
 *  2. 이 파일 내용을 모두 붙여 넣고 저장합니다.
 *  3. 위쪽 함수 목록에서 createAllForms 를 고르고 [실행]을 누릅니다.
 *     (처음 한 번은 Google 계정 권한 허용이 필요합니다.)
 *  4. [실행 로그]에 나오는 응답 주소(학생용)와 편집 주소를 확인합니다.
 *     폼 2개와 응답 시트 1개(탭 2개)가 내 Google Drive에 생깁니다.
 *
 * 문항을 고치려면 아래 ITEMS, SATISFACTION, ACTIVITIES, CHOICE_QUESTIONS 배열만 바꾸고 다시 실행하면 됩니다.
 * 다시 실행하면 새 폼이 또 만들어지니, 예전 폼은 Drive에서 지우세요.
 */

const TITLE = '캔위성 캠프 설문';
const SCALE = ['1 전혀 아니에요', '2 아닌 편이에요', '3 보통이에요', '4 그런 편이에요', '5 정말 그래요'];

const INTRO =
  '안녕하세요! 이 설문은 시험이 아니에요. 맞고 틀린 답이 없으니 내 생각과 가장 가까운 칸을 고르세요.\n' +
  '답한 내용은 연구에만 쓰고, 이름은 적지 않아요. 언제든 그만두고 싶으면 그만둬도 괜찮아요.';

// 사전·사후 공통 28문항. (R) = 역문항: 분석할 때 6에서 뺀 값으로 바꿉니다.
const ITEMS = [
  { domain: 'A. 과학·공학 흥미', rows: [
    'A1 과학 시간이 기다려져요.',
    'A2 무언가를 직접 만들고 고쳐 보는 것이 재미있어요.',
    'A3 기계나 전자 제품이 어떻게 움직이는지 궁금해요.',
    'A4 과학은 지루해요.',
    'A5 수업이 끝난 뒤에도 과학이나 만들기를 더 해 보고 싶어요.' ] },
  { domain: 'B. 자기효능감', rows: [
    'B1 설명서를 보면 센서와 선을 바르게 연결할 수 있어요.',
    'B2 코드를 고쳐서 내가 원하는 대로 바꿀 수 있어요.',
    'B3 오류가 나도 원인을 찾아 고칠 수 있어요.',
    'B4 어려운 만들기 활동도 끝까지 해낼 수 있어요.',
    'B5 코딩은 나에게 너무 어려워요.' ] },
  { domain: 'C. 생각하는 방법', rows: [
    'C1 큰 문제를 작은 단계로 나누어 해결할 수 있어요.',
    'C2 일이 일어나는 순서를 차례대로 생각할 수 있어요.',
    'C3 숫자나 그래프를 보고 무슨 일이 있었는지 알아낼 수 있어요.',
    'C4 같은 일을 되풀이할 때 더 쉬운 방법을 찾으려고 해요.',
    'C5 잘 안 될 때 하나씩 바꿔 보며 원인을 찾아요.' ] },
  { domain: 'D. 우주·위성', rows: [
    'D1 인공위성이 우리 생활에서 하는 일을 말할 수 있어요.',
    'D2 우주나 인공위성에 관한 뉴스가 나오면 관심이 가요.',
    'D3 언젠가 내가 만든 물건을 하늘이나 우주로 보내 보고 싶어요.',
    'D4 우주 기술은 나와 상관없는 일이에요.' ] },
  { domain: 'E. AI와 컴퓨터', rows: [
    'E1 AI 도구는 내가 배우고 만드는 데 도움이 돼요.',
    'E2 AI가 알려 준 답이 맞는지 스스로 확인해 봐야 해요.',
    'E3 AI나 컴퓨터를 이용해 새로운 것을 만들어 보고 싶어요.',
    'E4 컴퓨터로 데이터를 모으고 정리하는 일이 재미있어요.' ] },
  { domain: 'F. 나의 꿈', rows: [
    'F1 과학자나 공학자가 하는 일을 알고 있어요.',
    'F2 나도 커서 과학이나 공학과 관련된 일을 할 수 있을 것 같아요.',
    'F3 과학이나 공학 일을 하는 사람이 되고 싶어요.',
    'F4 과학이나 공학 일은 나 같은 사람과 맞지 않아요.',
    'F5 우주나 위성과 관련된 직업에 대해 더 알고 싶어요.' ] },
];

const SATISFACTION = [
  'G1 오늘 캠프는 재미있었어요.',
  'G2 오늘 배운 내용을 잘 이해했어요.',
  'G3 선생님 설명과 슬라이드가 이해하기 쉬웠어요.',
  'G4 활동 시간이 충분했어요.',
  'G5 비슷한 캠프가 있으면 또 참여하고 싶어요.',
  'G6 친구에게 이 캠프를 추천하고 싶어요.',
];

const ACTIVITIES = [
  '① 인공위성 이야기',
  '② 부품 알기와 선 연결하기',
  '③-1 아두이노 코딩 미션 (LED, 온도, 높이, 수평계)',
  '③-2 완성 캔위성 Wi-Fi 접속과 지상국',
  '④ 운동장 탐사 미션',
  '⑤ 1분 발표',
];

// 객관식 소감 문항. multi: true 는 여러 개 고르기(체크박스). 모두 '기타' 칸을 둡니다.
const CHOICE_QUESTIONS = [
  { title: 'H1 오늘 가장 기억에 남는 활동은 무엇인가요?', choices: [
    '인공위성 이야기', '부품 알기와 선 연결하기', '아두이노 코딩 미션',
    '지상국으로 데이터 받기', '운동장 탐사 미션', '1분 발표'] },
  { title: 'H2 가장 어려웠던 것은 무엇인가요?', choices: [
    '선 연결하기', '코드 고치기', '업로드·오류 해결', 'Wi-Fi·지상국 연결',
    '그래프·데이터 읽기', '발표하기', '어려운 것 없었음'] },
  { title: 'H3 어려울 때 어떻게 해결했나요? (여러 개 골라도 돼요)', multi: true, choices: [
    '혼자 다시 해 봄', '설명서·슬라이드를 다시 봄', '친구에게 물어봄',
    '선생님께 물어봄', 'AI 도구에 물어봄', '해결하지 못함'] },
  { title: 'H4 캔위성을 만들고 나서 인공위성에 대한 생각은 어떻게 달라졌나요?', choices: [
    '인공위성이 어떻게 일하는지 알게 됨', '나도 만들 수 있을 것 같음',
    '생각보다 어렵다고 느낌', '더 알고 싶어짐', '달라진 것 없음'] },
  { title: 'H5 캔위성에 기능을 하나 더 넣는다면?', choices: [
    '더 좋은 카메라', '낙하산 자동 펼치기', '더 멀리 보내는 통신',
    '공기 질·먼지 센서', '소리·빛 센서', '스스로 움직이기'] },
  { title: 'H6 캠프에서 바뀌었으면 하는 점은? (여러 개 골라도 돼요)', multi: true, choices: [
    '시간을 더 길게', '설명을 더 쉽게', '쉬는 시간을 더', '운동장 활동을 더',
    '코딩 시간을 더', '바꿀 것 없음'] },
];

function createAllForms() {
  const sheet = SpreadsheetApp.create(TITLE + ' 응답');
  const pre = buildForm_('사전', sheet);
  const post = buildForm_('사후', sheet);
  Logger.log('응답 시트: ' + sheet.getUrl());
  [pre, post].forEach(function (f) {
    Logger.log(f.getTitle());
    Logger.log('  학생용 주소: ' + f.getPublishedUrl());
    Logger.log('  편집 주소:   ' + f.getEditUrl());
  });
}

function buildForm_(phase, sheet) {
  const isPre = phase === '사전';
  const form = FormApp.create(TITLE + ' (' + phase + ')');
  form.setDescription(INTRO)
      .setCollectEmail(false)
      .setLimitOneResponsePerUser(false)  // 학생 계정 없이 공용 기기로 응답
      .setShowLinkToRespondAgain(false)
      .setProgressBar(true)
      .setConfirmationMessage('고마워요! 설문이 끝났어요.');

  // 1쪽: 참여 동의 (아니요 → 바로 제출)
  const consent = form.addMultipleChoiceItem()
      .setTitle('설문에 답해 줄 수 있나요?')
      .setHelpText('답하지 않아도 캠프 활동에는 아무 불이익이 없어요.')
      .setRequired(true);

  // 2쪽: 기본 정보
  const infoPage = form.addPageBreakItem().setTitle('나에 대해');
  consent.setChoices([
    consent.createChoice('네, 답할게요', infoPage),
    consent.createChoice('아니요', FormApp.PageNavigationType.SUBMIT),
  ]);

  form.addTextItem()
      .setTitle('내 캔위성 번호')
      .setHelpText('캔위성 LED에 나온 번호나 스티커 번호를 적어요. (예: A1B2, 07)')
      .setRequired(true);

  if (isPre) {
    addChoice_(form, '학년', ['5학년', '6학년']);
    addChoice_(form, '성별', ['남', '여', '답하고 싶지 않음']);
    addChoice_(form, '아두이노나 마이크로비트 같은 보드로 코딩해 본 적이 있나요?', ['없다', '1–2번', '3번 이상']);
    addChoice_(form, '블록 코딩(엔트리, 스크래치 등)을 해 본 적이 있나요?', ['없다', '조금', '자주']);
    addChoice_(form, '과학 캠프나 메이커 수업에 참여해 본 적이 있나요?', ['없다', '있다']);
  }

  // 공통 28문항: 영역마다 한 쪽
  ITEMS.forEach(function (g) {
    form.addPageBreakItem().setTitle(g.domain).setHelpText('내 생각과 가장 가까운 칸을 하나씩 골라요.');
    addGrid_(form, g.domain, g.rows);
  });

  if (!isPre) {
    form.addPageBreakItem().setTitle('오늘 캠프는 어땠나요?');
    addGrid_(form, '캠프 만족도', SATISFACTION);

    form.addPageBreakItem().setTitle('활동별로 알려 주세요');
    form.addGridItem()
        .setTitle('활동이 얼마나 재미있었나요?')
        .setRows(ACTIVITIES)
        .setColumns(['1 하나도 재미없음', '2', '3', '4', '5 정말 재미있음'])
        .setRequired(true);
    form.addGridItem()
        .setTitle('활동이 얼마나 어려웠나요?')
        .setRows(ACTIVITIES)
        .setColumns(['1 아주 쉬움', '2', '3', '4', '5 아주 어려움'])
        .setRequired(true);

    form.addPageBreakItem().setTitle('내 생각 고르기');
    CHOICE_QUESTIONS.forEach(function (q) {
      const item = q.multi ? form.addCheckboxItem() : form.addMultipleChoiceItem();
      item.setTitle(q.title).setChoiceValues(q.choices).showOtherOption(true).setRequired(true);
    });
  }

  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());
  return form;
}

function addChoice_(form, title, choices) {
  form.addMultipleChoiceItem().setTitle(title).setChoiceValues(choices).setRequired(true);
}

function addGrid_(form, title, rows) {
  form.addGridItem().setTitle(title).setRows(rows).setColumns(SCALE).setRequired(true);
}
