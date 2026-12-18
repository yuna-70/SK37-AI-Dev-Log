// TIL: 함수 표현식 — 이름 없는 함수를 변수에 담아 쓰기 (2026-12-16) — 개념 설명은 README.md 참고

// 함수 표현식: 함수를 하나의 '값'으로 취급해 변수에 대입한다
let sum = function (a, b) {
    return a + b;
}

// 실행할 때는 변수 이름 뒤에 소괄호를 붙인다. 변수를 함수처럼 쓰는 것이다
const output1 = sum(10, 20)

// 두 번째 호출 (수업 파일 주석에는 "재할당"으로 적혀 있었는데, 같은 함수를 한 번 더 부르는 것이다)
const output2 = sum(20, 300)

console.log(`첫 번째 실행 결과: ${output1}`)
console.log(`두 번째 실행 결과: ${output2}`)
