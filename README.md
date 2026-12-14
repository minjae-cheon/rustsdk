# Rust 기초 — C++20 및 Go와 비교

1장에서는 Cargo 프로젝트의 파일 구성과 실행 흐름을 먼저 살펴봅니다. 2~12장에서는 변수와 함수부터 소유권, 오류 처리, 반복자까지 주제별로 Rust, C++20, Go의 코드와 실제 실행 결과를 비교합니다.

**[GitHub Pages에서 읽기](https://minjae-cheon.github.io/rustsdk/)** · [01장 · 프로젝트 구조부터 읽기](lessons/01.md) · [EPUB 다운로드](book/rust-basics.epub?raw=true) · [Cargo 예제 프로젝트](examples/number_parser/)

## 목차

| 장 | 주제 | 핵심 내용 |
| --- | --- | --- |
| 01 | [Cargo 패키지와 프로젝트 구조](lessons/01.md) | 매니페스트, 라이브러리, 실행 파일, 통합 테스트 |
| 02 | [변수와 타입 추론](lessons/02.md) | `let`, `mut`, 재대입과 섀도잉 |
| 03 | [함수와 반환 표현식](lessons/03.md) | `if`, 세미콜론, `()`, 조기 반환 |
| 04 | [배열과 반복문](lessons/04.md) | 고정 길이 배열, 범위, 원소 복사 |
| 05 | [소유권과 이동](lessons/05.md) | `Copy`, 이동 후 접근, `clone` |
| 06 | [참조와 빌림](lessons/06.md) | `&T`, `&mut T`, 마지막 사용 시점 |
| 07 | [문자열과 UTF-8](lessons/07.md) | 바이트 수, 문자 경계, 슬라이스 |
| 08 | [구조체와 메서드](lessons/08.md) | `struct`, `impl`, `self` |
| 09 | [열거형과 패턴 매칭](lessons/09.md) | 데이터가 있는 변형, `match`의 완전성 |
| 10 | [Option과 값의 부재](lessons/10.md) | `Some(0)`과 `None`, `get`, `unwrap_or` |
| 11 | [Result와 오류 전파](lessons/11.md) | `Ok`, `Err`, `?`, 숫자 변환 오류 |
| 12 | [벡터와 반복자](lessons/12.md) | `Vec`, `iter`, `into_iter`, 클로저와 지연 평가 |

## 언어별 동작 비교

| 연산 | Rust | C++20 | Go |
| --- | --- | --- | --- |
| [문자열 변수 초기화](lessons/05.md) | `let b = a;`는 `String`의 소유권 이동 | `std::string b = a;`는 복사 생성 | `b := a`는 불변 문자열 값 복사 |
| [공유 참조를 다시 쓰기 전에 원본 변경](lessons/06.md) | 빌림 충돌로 컴파일 오류 | 원본 객체를 변경하면 `const` 참조로 새 값 확인 가능 | 변수에 대한 포인터로 새 값 확인 가능 |
| [값이 없을 수 있는 조회](lessons/10.md) | `Option<i32>` | `std::optional<int>` | `(int, bool)` |
| [오류 처리](lessons/11.md) | `Result<T, E>`와 `?` | `std::from_chars`의 오류 코드와 종료 위치 | `(value, error)`와 `if err != nil` |

## 검증 범위

- Rust 2024 실행 예제 26개와 의도한 컴파일 오류 4개
- C++20 실행 예제 11개와 Go 실행 예제 11개
- [number_parser](examples/number_parser/) 실행 결과와 통합 테스트 3개

컴파일 오류는 첫 진단 줄을 인용하고 원인을 본문에 설명했습니다. [검증 방법 및 도구 버전](tools/README.md)
