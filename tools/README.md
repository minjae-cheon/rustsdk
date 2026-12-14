# 예제 검증 및 문서 생성

[목차](../README.md)

## 검증 환경

Linux에서 Python 3.12, Rust 1.100.1과 Cargo, GCC 14.2의 `g++`, Go 1.27.5, Pandoc 3.1.11.1을 사용했습니다. 컴파일러 버전에 따라 진단 문구가 달라질 수 있습니다.

## 코드 및 출력 검사

저장소 루트에서 `python3 tools/check.py`를 실행합니다. 검사기는 원고에 담긴 코드를 실행하므로 신뢰할 수 있는 원고에만 사용합니다.

- 1장에서는 원고에 실린 매니페스트와 소스가 실제 프로젝트 파일과 같은지 확인합니다. Cargo로 바이너리의 출력과 통합 테스트 결과를 검사합니다.
- 2~12장에서는 `rust`, `cpp`, `go` 블록을 각각 독립된 프로그램으로 컴파일합니다. 실행한 표준 출력을 뒤따르는 `text` 블록과 공백, 개행까지 비교합니다.
- `rust,compile_fail` 블록은 컴파일이 실패해야 하며 첫 오류 줄을 비교합니다.

## Cargo 프로젝트

`examples/number_parser/`에서 사용하는 명령입니다. 표준 라이브러리만 사용합니다.

```sh
cargo run --frozen --quiet
cargo test --frozen
cargo fmt --check
cargo clippy --all-targets --frozen -- -D warnings
```

## HTML 및 EPUB

저장소 루트에서 `python3 tools/book.py`를 실행하면 예제 검증 후 `dist/rust-basics.html`과 `dist/rust-basics.epub`을 생성합니다. 각 장의 마지막 구분선 아래에 있는 저장소 탐색 링크는 제외합니다. EPUB 갱신 시에는 생성된 파일을 `book/rust-basics.epub`에 복사합니다.
