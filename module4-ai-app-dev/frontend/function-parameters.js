// TIL: 매개변수(parameter)와 인수(argument) (2026-12-16) — 개념 설명은 README.md 참고

// 함수 정의: n이 매개변수 — 함수를 선언할 때 외부에서 값을 받는 변수
function calcSum(n) {
    let sum = 0;
    for (let i = 1; i <= n; i++) {
        // sum = sum + i
        sum += i
    }
    console.log(`1부터 ${n}까지 더하면 ${sum}입니다.`);
}

// 함수 실행: 20이 인수 — 호출할 때 실제로 넘기는 값
calcSum(20);
