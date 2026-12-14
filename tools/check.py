"""Compile the Rust, C++ and Go examples and compare results with the book."""

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

LESSONS = Path(__file__).resolve().parents[1] / "lessons"
FENCE = "```"
COMPILERS = {
    "rust": ["rustc", "--edition=2024", "--color=never", "-o", "main"],
    "cpp": ["g++", "-std=c++20", "-Wall", "-Wextra", "-Werror", "-o", "main"],
    "go": ["go", "build", "-o", "main"],
}


def examples(path):
    lines = enumerate(path.read_text(encoding="utf-8").splitlines(keepends=True), 1)

    def block(start):
        body = []
        for number, line in lines:
            if line.strip() == FENCE:
                return "".join(body)
            if line.lstrip().startswith(FENCE):
                raise ValueError(f"{path.name}:{number} 앞 블록이 닫히지 않았습니다.")
            body.append(line)
        raise ValueError(f"{path.name}:{start} 블록이 닫히지 않았습니다.")

    for number, line in lines:
        tag = line.strip()
        if not tag.startswith((FENCE, "~~~")):
            continue
        where = f"{path.name}:{number}"
        compile_fail = tag == FENCE + "rust,compile_fail"
        lang = "rust" if compile_fail else tag.removeprefix(FENCE)
        if lang not in COMPILERS:
            raise ValueError(f"{where} 예상하지 못한 블록 {tag!r}")
        source = block(number)
        caption = "**컴파일 오류**" if compile_fail else "**실행 결과**"
        if next((s.strip() for _, s in lines if s.strip()), "") != caption:
            raise ValueError(f"{where} 예제 뒤에 {caption} 제목이 필요합니다.")
        start, output = next(((i, s) for i, s in lines if s.strip()), (None, ""))
        if output.strip() != FENCE + "text":
            raise ValueError(f"{where} 예제 바로 뒤에 text 블록이 필요합니다.")
        yield where, lang, source, block(start), compile_fail


def check(where, lang, source, expected, compile_fail):
    with TemporaryDirectory() as tmp:
        filename = "main.rs" if lang == "rust" else f"main.{lang}"
        Path(tmp, filename).write_text(source, encoding="utf-8")
        cmd = COMPILERS[lang].copy()
        if lang == "rust" and not compile_fail:
            cmd.append("-Dwarnings")
        cmd.append(filename)
        build = subprocess.run(cmd, cwd=tmp, capture_output=True, timeout=90)
        if compile_fail:
            if build.returncode == 0:
                raise ValueError(f"{where} 오류 예제가 컴파일에 성공했습니다.")
            diagnostics = build.stderr.splitlines(keepends=True)
            actual = next((line for line in diagnostics if line.startswith(b"error")), b"")
            if not actual:
                raise ValueError(f"{where} 컴파일러 진단을 찾지 못했습니다.\n{build.stderr.decode()}")
        else:
            if build.returncode:
                raise ValueError(f"{where} 컴파일 실패\n{build.stderr.decode()}")
            run = subprocess.run(["./main"], cwd=tmp, capture_output=True, timeout=5)
            if run.returncode:
                raise ValueError(f"{where} 실행 실패\n{run.stderr.decode()}")
            actual = run.stdout
        if actual != expected.encode("utf-8"):
            raise ValueError(f"{where} 결과 불일치\n본문 {expected!r}\n실제 {actual.decode()!r}")


def main():
    from project import check_project
    check_project()

    runs = dict.fromkeys(COMPILERS, 0)
    errors = 0
    for chapter in range(2, 13):
        path = LESSONS / f"{chapter:02}.md"
        cases = list(examples(path))
        if not cases:
            raise ValueError(f"{path.name} 예제가 없습니다.")
        for where, lang, source, expected, compile_fail in cases:
            check(where, lang, source, expected, compile_fail)
            if compile_fail:
                errors += 1
            else:
                runs[lang] += 1
    print(f"02–12장 실행 결과 검증 완료 · Rust {runs['rust']}개 · C++ {runs['cpp']}개 "
          f"· Go {runs['go']}개 · 의도한 Rust 컴파일 오류 {errors}개")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
