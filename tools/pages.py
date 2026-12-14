"""Build GitHub Pages from the canonical lesson files, without changing them."""

import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist/pages"

# Pick the Rust example that corresponds to the C++ and Go programs.
# 04 already has a dedicated Rust subsection in the comparison.
RUST_SECTIONS = {
    "02": "변수 선언과 재대입",
    "03": "조건식의 반환값",
    "05": "clone을 이용한 명시적 복제",
    "06": "공유 빌림과 가변 빌림의 충돌",
    "07": "바이트 수와 문자 수",
    "08": "메서드와 수신자",
    "09": "변형의 생성과 분해",
    "10": "조회 결과에서 값 꺼내기",
    "11": "물음표 연산자로 오류 전파하기",
    "12": "필터링과 변환, 합계",
}


def prepare(path):
    content = path.read_text(encoding="utf-8").split("\n---\n")[0]
    title, body = content.split("\n", 1)
    if not title.startswith(f"# {path.stem}. "):
        raise ValueError(f"장 번호와 제목 확인 필요: {path}")
    if path.stem in RUST_SECTIONS:
        heading = RUST_SECTIONS[path.stem]
        section = body.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
        sample = re.search(r"```rust.*?```\s+\*\*.*?\*\*\s+```text\n.*?\n```", section, re.S)
        if not sample:
            raise ValueError(f"Rust 비교 예제가 없습니다: {path}")
        body = body.replace("### C++20\n", f"### Rust\n\n{sample[0]}\n\n### C++20\n")
    if path.stem != "01":
        assert re.findall(r"^### (.+)$", body, re.M) == ["Rust", "C++20", "Go"]
    return title[6:], title + "\n" + body


def build():
    with TemporaryDirectory() as tmp:
        book = Path(tmp) / "book"
        shutil.copytree(ROOT / "pages", book)
        src = book / "src"
        src.mkdir()
        summary = ["# 목차", ""]
        for n in range(1, 13):
            path = ROOT / "lessons" / f"{n:02}.md"
            title, page = prepare(path)
            summary.append(f"- [{title}]({path.name})")
            (src / path.name).write_text(page, encoding="utf-8")
        (src / "SUMMARY.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
        subprocess.run(["mdbook", "build", str(book), "-d", str(OUTPUT)], check=True)
    shutil.copyfile(ROOT / "book/rust-basics.epub", OUTPUT / "rust-basics.epub")


if __name__ == "__main__":
    build()
