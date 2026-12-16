// TIL: 참조형 자료형 — Object와 Array (2026-12-15) — 개념 설명은 README.md 참고

// 1) Object — 파이썬의 dict처럼 Key-Value 쌍으로 저장한다
const user = {
    name: "홍길동",
    age: 25
};

console.log("Object 전체:", user);

// 값을 꺼내는 방법이 두 가지다. 결과는 같다
console.log("이름 추출: ", user["name"]);   // 대괄호 + 문자열 키
console.log("이름 추출: ", user.name);      // 점 표기법

// 2) Array — 겉으로는 파이썬 리스트 같지만 본질은 인덱스를 key로 가지는 Object다
const fruits = ["apple", "banana", "cherry"];

console.log("Array 전체: ", fruits);

// 그래서 숫자 0이 아니라 문자열 "0"으로 꺼내도 똑같이 나온다
// 객체의 키는 원래 문자열이라 fruits[0]도 내부에서 fruits["0"]으로 바뀌기 때문이다
// (파이썬 리스트에 "0"을 넣으면 TypeError가 난다)
console.log("인덱스 문자열로 데이터 꺼내기:", fruits["0"]);
