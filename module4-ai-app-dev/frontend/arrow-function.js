// TIL: 화살표 함수 (Arrow Function) (2026-12-16) — 개념 설명은 README.md 참고

// 함수 표현식에서 function 키워드·중괄호·return을 생략한 형태
// 바로 위 function-expression.js의 sum과 하는 일이 완전히 같다
let sum = (a, b) => a + b;

// 실행 방법도 함수 표현식과 같다
const output1 = sum(10, 20)

// 두 번째 호출
const output2 = sum(20, 300)

console.log(`첫 번째 실행 결과: ${output1}`)
console.log(`두 번째 실행 결과: ${output2}`)
