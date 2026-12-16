// TIL: 반복문 — for, for...of, break, continue (2026-12-15) — 개념 설명은 README.md 참고

// 1. 일반 for문 — 몇 번 돌지를 내가 숫자로 정하는 반복
// for (초기화식; 조건식; 증감식) { 실행문; }
console.log("--- 1. 대기 번호 호출 시작 ---");

for (let i = 1; i <= 5; i++) {
    console.log("[창구 호출] 손님 번호: ", i)
}

// 2. for...of — 배열의 값을 하나씩 꺼내는 반복 (파이썬의 for x in list와 같은 자리)
console.log("--- 2. 카페 주문 처리 시작 ---");

const orders = ["아메리카노", "품절", "카페라떼", "마감", "바닐라라떼"];

for (const menu of orders) {
    // continue: 이번 회차만 건너뛰고 다음으로 넘어간다
    if (menu === "품절") {
        console.log("[건너뜀] 품절된 메뉴는 만들 수 없습니다.");
        continue;
    }

    // break: 반복문 자체를 즉시 끝낸다 (뒤에 남은 "바닐라라떼"는 처리되지 않는다)
    if (menu === "마감") {
        console.log("[종료] 영업이 마감되어 주문 처리를 중단합니다.");
        break;
    }

    console.log("[제조] 주문하신 메뉴를 만들고 있습니다:", menu);
}
