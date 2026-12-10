import re
from pathlib import Path

from app.retriever import search

QUESTIONS_DIR = Path("test/questions")
TOP_K = 3
SOURCE_PATTERN = re.compile(r"Nguồn đúng:\s*(.+?),\s*trang\s*(\d+)")


def load_case(path: Path) -> tuple[str, str, int]:
    text = path.read_text(encoding="utf-8")
    match = SOURCE_PATTERN.search(text)
    if match is None:
        raise ValueError(f"{path.name}: missing line 'Nguồn đúng: <file>, trang <số>'")
    return text.splitlines()[0], match[1].strip(), int(match[2])


def find_rank(results, file: str, page: int) -> int | None:
    for rank, (doc, _) in enumerate(results, start=1):
        meta = doc.metadata
        if Path(meta["source"]).name == file and meta.get("page") == page:
            return rank
    return None


def write_answer(path: Path, question: str, results, rank: int | None) -> None:
    lines = [f"# {question}", ""]
    for doc, score in results:
        meta = doc.metadata
        lines += [f"## [{score:.3f}] {Path(meta['source']).name} - page {meta.get('page', '-')}",
                  doc.page_content, ""]
    lines.append(f"Result: {'Hit (top-' + str(rank) + ')' if rank else 'Miss'}")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    paths = sorted(QUESTIONS_DIR.glob("question*.md"), key=lambda p: int(p.stem[8:]))
    hits = 0
    for path in paths:
        question, file, page = load_case(path)
        results = search(question, k=TOP_K)
        rank = find_rank(results, file, page)
        hits += rank is not None
        write_answer(path.with_name(path.name.replace("question", "answer")), question, results, rank)
        print(f"{path.stem:<11} {'HIT top-' + str(rank) if rank else 'MISS':<10} {question[:60]}")
    print(f"\nHit rate@{TOP_K}: {hits}/{len(paths)}")


if __name__ == "__main__":
    main()