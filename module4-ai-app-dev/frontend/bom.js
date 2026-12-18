// TIL: BOM — window · location · navigator · screen (2026-12-17) — 개념 설명은 README.md 참고

// 1. document 객체(DOM 진입점)로 버튼 및 출력 영역 찾기
const infoBtn = document.querySelector("#info-btn");
const infoBox = document.querySelector("#info-box");
const alertBtn = document.querySelector("#alert-btn");
const reloadBtn = document.querySelector("#reload-btn");

// 2. 브라우저 및 화면 정보 조회 (window, location, navigator, screen)
infoBtn.addEventListener("click", () => {
  // 전부 window의 하위 객체라서 window.를 생략하고 바로 쓸 수 있다
  const result = [
    `• 현재 주소 (location.href): ${location.href}`,
    `• 브라우저 창 너비 (window.innerWidth): ${window.innerWidth}px`,
    `• 모니터 해상도 (screen): ${screen.width} x ${screen.height}`,
    `• 브라우저 언어 (navigator.language): ${navigator.language}`,
    `• 인터넷 연결 (navigator.onLine): ${navigator.onLine}`
  ];

  // join(): 배열의 모든 요소를 구분자로 이어 하나의 문자열로 만든다
  // 줄바꿈(\n)이 화면에 먹으려면 CSS의 white-space: pre-line이 필요하다
  infoBox.textContent = result.join("\n");

  console.log("[BOM] 브라우저 정보 조회 완료");
});

// 3. window.alert(): 브라우저 기본 알림창 띄우기
alertBtn.addEventListener("click", () => {
  window.alert("안녕하세요! window.alert() 알림창입니다.");
  console.log("[WINDOW] 알림창 확인 완료");
});

// 4. window.confirm() + location.reload(): 확인을 받은 뒤에만 새로고침
// confirm()은 확인이면 true, 취소면 false를 돌려준다
reloadBtn.addEventListener("click", () => {
  if (window.confirm("현재 페이지를 새로고침할까요?")) {
    location.reload();
  }
});
