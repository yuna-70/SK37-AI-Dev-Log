// TIL: 콜백 함수 — 다른 함수의 인자로 넘기는 함수 (2026-12-16) — 개념 설명은 README.md 참고

// 1. 콜백으로 넘길 함수를 먼저 정의한다
function greet(name) {
    console.log(`안녕하세요, ${name}님!`)
}

// 2. 함수를 매개변수로 받는 함수를 정의한다
function processUserInput(callback) {
    const userName = "홍길동";

    // 넘겨받은 함수를 여기서 실행한다. 실행 시점과 넘길 값은 받는 쪽이 정한다
    callback(userName);
}

// 3. 실행 — greet() 가 아니라 greet 로 넘긴다
// 괄호를 붙이면 '지금 실행한 결과'를 넘기는 게 되고, 안 붙여야 '함수 자체'를 넘긴다
processUserInput(greet);
