// TIL: 이벤트 리스너와 이벤트 객체 — submit · input · keydown (2026-12-16) — 개념 설명은 README.md 참고

// 1. 메모리에 이미 생성된 DOM 객체 찾기 (탐색)
const form = document.querySelector("#item-form");
const input = document.querySelector("#item-input");
const list = document.querySelector("#item-list");


// 2. 폼 제출(submit) 이벤트: 새 항목 DOM 객체 생성 및 추가
// addEventListener("이벤트 종류", 콜백 함수) — 콜백의 첫 매개변수로 이벤트 객체가 들어온다
form.addEventListener("submit", (event) => {
  // 폼 제출 시 페이지가 새로고침되는 브라우저 기본 동작 차단
  // 이게 없으면 화면이 새로고침되면서 콘솔 로그도 추가한 항목도 사라진다
  event.preventDefault();

  const value = input.value.trim();
  if (!value) {
    console.warn("[경고] 빈 값은 추가할 수 없습니다.");
    return;
  }

  // (1) 새로운 DOM 객체 생성 — 아직 화면에는 없고 메모리에만 있다
  const li = document.createElement("li");
  const span = document.createElement("span");
  const deleteBtn = document.createElement("button");

  // (2) 생성된 DOM 객체의 프로퍼티 설정
  span.textContent = value;
  deleteBtn.type = "button";   // button의 기본 type은 submit이라 명시해두는 편이 안전하다
  deleteBtn.className = "delete-btn";
  deleteBtn.textContent = "삭제";

  // (3) 삭제 버튼에 클릭 이벤트 리스너를 직접 부착
  // 항목마다 새로 만들어지는 버튼이므로 만들 때 같이 달아준다
  deleteBtn.addEventListener("click", () => {
    li.remove();   // 부모 li 객체를 DOM에서 제거
    console.log(`[DELETE] 항목 삭제 완료: "${value}"`);
  });

  // (4) DOM 트리에 조립해 넣는 순간 화면에 나타난다
  li.append(span, deleteBtn);
  list.appendChild(li);
  console.log(`[SUBMIT] 새로운 항목 추가: "${value}"`);

  // (5) 입력창 비우고 포커스 유지
  input.value = "";
  input.focus();
});

// 3. 실시간 입력(input) 이벤트: 글자 하나 칠 때마다 발생
// event.target은 이벤트가 일어난 요소 자신이다
input.addEventListener("input", (event) => {
  console.log(`[INPUT] 현재 입력값: ${event.target.value}`);
});

// 4. 키보드(keydown) 이벤트: KeyboardEvent의 event.key로 어떤 키인지 알 수 있다
input.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    input.value = "";
    console.log("[KEYDOWN] ESC 키가 눌려 입력창을 초기화했습니다.");
  }
});
