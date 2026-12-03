import pytest
from tools.patch_audit import summarize_unified_diff, changed_files_from_paths

def test_diff_summary_counts_changes_and_files():
    diff = "diff --git a/a.py b/a.py\n+++ b/a.py\n+new\n-old\n"
    result = summarize_unified_diff(diff)
    assert result.files == ["a.py"]
    assert result.additions == 1
    assert result.deletions == 1

def test_rejects_parent_traversal():
    with pytest.raises(ValueError):
        changed_files_from_paths(["src/a.py", "../outside.py"])
