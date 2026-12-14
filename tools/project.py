"""Check the Cargo package against the source and output in chapter 01."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "examples" / "number_parser"


def check_project():
    chapter = (ROOT / "lessons/01.md").read_text(encoding="utf-8")
    for name in ["Cargo.toml", "src/lib.rs", "src/main.rs", "tests/parse.rs"]:
        source = (PROJECT / name).read_text(encoding="utf-8")
        language = "toml" if name.endswith(".toml") else "rust"
        if f"## {name}\n\n```{language}\n{source}```" not in chapter:
            raise ValueError(f"01장 본문과 {name}의 내용이 다릅니다.")

    def cargo(*args):
        result = subprocess.run(
            ["cargo", *args], cwd=PROJECT, capture_output=True, text=True, timeout=90
        )
        if result.returncode:
            raise ValueError(result.stdout + result.stderr)
        return result.stdout

    output = cargo("run", "--quiet", "--frozen")
    if f"**실행 결과**\n\n```text\n{output}```" not in chapter:
        raise ValueError(f"01장 실행 결과 불일치\n{output}")
    tests = cargo("test", "--frozen", "--test", "parse")
    if not re.search(r"test result: ok\. 3 passed; 0 failed; 0 ignored;", tests):
        raise ValueError(f"01장 테스트 3개 통과 여부를 확인할 수 없습니다.\n{tests}")
    print("01장 Cargo 프로젝트 · 소스 및 출력 일치 · 통합 테스트 3개 통과")
