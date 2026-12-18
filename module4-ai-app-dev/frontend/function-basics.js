// TIL: 함수 선언과 호출 — 1부터 10까지 더하기 (2026-12-16) — 개념 설명은 README.md 참고

// 함수 정의: function 예약어 + 함수 이름 + 중괄호 안에 실행문
function calcSum() {
    let sum = 0;
    for (let i = 1; i <= 10; i++) {
        // sum += i -> 'sum = sum + i'와 같다
        // 수업 파일에는 sum += 1로 되어 있어 1을 열 번 더한 10이 나왔다 (README 참고)
        sum += i;
    }
    console.log(`1부터 10까지 더하면 ${sum}입니다.`)
}

// 함수 실행(호출): 이름 뒤에 소괄호를 붙인다
calcSum();
