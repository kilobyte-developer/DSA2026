from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START_MARKER = "<!-- LEETCODE_STATS_START -->"
END_MARKER = "<!-- LEETCODE_STATS_END -->"
PROBLEM_DIRECTORY = re.compile(r"^\d{4}-.+")
DIFFICULTY = re.compile(r"<h3>\s*(Easy|Medium|Hard)\s*</h3>", re.IGNORECASE)


def main():
    counts = {"easy": 0, "medium": 0, "hard": 0}

    for problem_dir in ROOT.iterdir():
        if not problem_dir.is_dir() or not PROBLEM_DIRECTORY.match(problem_dir.name):
            continue

        has_solution = any(
            path.is_file() and path.name.casefold() != "readme.md"
            for path in problem_dir.iterdir()
        )
        if not has_solution:
            continue

        problem_readme = problem_dir / "README.md"
        if not problem_readme.is_file():
            raise ValueError(f"Missing README with difficulty metadata: {problem_dir.name}")

        match = DIFFICULTY.search(problem_readme.read_text(encoding="utf-8"))
        if not match:
            raise ValueError(f"Missing Easy/Medium/Hard difficulty: {problem_dir.name}")
        counts[match.group(1).lower()] += 1

    total = sum(counts.values())
    stats = "\n".join(
        [
            START_MARKER,
            "## LeetCode Progress",
            "",
            "Updated automatically when solutions are pushed to the repository.",
            "",
            "| Total Solved | Easy | Medium | Hard |",
            "| ---: | ---: | ---: | ---: |",
            f"| {total} | {counts['easy']} | {counts['medium']} | {counts['hard']} |",
            END_MARKER,
        ]
    )

    readme = README.read_text(encoding="utf-8")
    section = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    if len(section.findall(readme)) != 1:
        raise ValueError("README must contain exactly one LeetCode stats marker section")
    updated_readme = section.sub(lambda _: stats, readme, count=1)

    if updated_readme != readme:
        README.write_text(updated_readme, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
