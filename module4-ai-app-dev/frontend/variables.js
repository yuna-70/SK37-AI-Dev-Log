// TIL: let과 const의 차이 (2026-12-15) — 개념 설명은 README.md 참고

console.log("--- let, const 차이점 실습 ---");

// let: 재할당 가능 — 값을 바꿔야 하는 변수에 쓴다
let currentLevel = 1;
currentLevel = 2;
console.log("let 결과 (레벨 변경):", currentLevel);

// let: 중복 선언 불가능 — 같은 이름으로 또 선언할 수 없다
// 아래 주석을 풀면 SyntaxError가 나고, 파싱 단계에서 걸리므로 이 파일이 통째로 실행되지 않는다
// (위의 console.log도 안 찍힌다)
// let currentLevel = 5;

// const: 재할당 불가능 — 값이 끝까지 그대로인 상수
const PI = 3.14159;
console.log("const 결과 (원주율):", PI)

// 아래 주석을 풀면 TypeError가 난다
// 이건 실행 중에 걸리는 에러라 이 줄 위쪽 코드는 정상적으로 다 돌고 나서 멈춘다
// PI = 3.14;
