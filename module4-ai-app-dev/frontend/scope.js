// TIL: 변수와 스코프(scope) — 전역 변수와 블록 변수 (2026-12-16) — 개념 설명은 README.md 참고

// 전역 변수: 중괄호 밖에서 선언 -> 코드 어디서든 접근 가능
let goldPrice = 1000;

function jewelryStore() {
    // 지역 변수: 이 함수 블록 안에서만 쓸 수 있다
    let silverPrice = 500;

    console.log("--- 함수 블록 내부에서 가격 확인 ---");
    console.log("금값(전역):", goldPrice);       // 접근 가능
    console.log("은값(지역):", silverPrice);     // 접근 가능

    if (goldPrice > 500) {
        // 블록 변수: 이 if 중괄호 안에서만 쓸 수 있다
        let diamondPrice = 5000;

        console.log("--- 조건문 블록 안에서 가격 확인 ---");
        console.log("다이아(블록):", diamondPrice);   // 접근 가능 (같은 블록 안)
        console.log("은값(상위 블록):", silverPrice);  // 접근 가능 (바깥 블록은 들여다볼 수 있다)
    }

    // 수업 파일은 이 줄이 주석 없이 열려 있어 ReferenceError로 멈췄다 (README 참고)
    // let은 블록 스코프라 if 중괄호를 벗어나면 존재하지 않는다
    // console.log("다이아(블록):", diamondPrice);
}

jewelryStore()

console.log("--- 함수 블록 밖(전역)에서 가격 확인 ---");
console.log("금값(전역):", goldPrice);       // 접근 가능
// console.log("은값(지역):", silverPrice);  // 주석을 풀면 ReferenceError (함수 밖으로는 못 나온다)
