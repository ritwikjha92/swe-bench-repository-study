from dataclasses import dataclass
from pathlib import Path

@dataclass
class PatchSummary:
    files: list[str]
    additions: int
    deletions: int

def summarize_unified_diff(diff: str) -> PatchSummary:
    files, additions, deletions = [], 0, 0
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            files.append(line[6:])
        elif line.startswith("+") and not line.startswith("+++"):
            additions += 1
        elif line.startswith("-") and not line.startswith("---"):
            deletions += 1
    return PatchSummary(sorted(set(files)), additions, deletions)

def changed_files_from_paths(paths: list[str]) -> list[str]:
    normalized = [str(Path(p)) for p in paths]
    if any(p.startswith("../") or p == ".." for p in normalized):
        raise ValueError("Paths must remain inside the repository")
    return sorted(set(normalized))
