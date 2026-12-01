#  Copyright 2026 VCF Operations vCommunity Management Pack
"""T-REPO-009a: find_knowledge_link_problems on fixture Markdown.

Run from the "Management Pack" folder:  python -m pytest tests
"""
import importlib.util
from pathlib import Path

CHECKER = Path(__file__).resolve().parents[2] / "tools" / "check-docs" / "check_links.py"
spec = importlib.util.spec_from_file_location("check_links", CHECKER)
check_links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_links)
find = check_links.find_knowledge_link_problems

AGENT = "https://github.com/e1-rahabok/agent-e2/blob/main"


def targets(text):
    return [t for _, t, _ in find(text)]


def test_knowledge_link_is_returned():
    url = f"{AGENT}/ai-knowledge/vsphere/cpu.md#ready"
    assert targets(f"See [CPU]({url}).") == [url]


def test_old_knowledge_folder_is_returned():
    url = f"{AGENT}/knowledge/vsphere/cpu.md"
    assert targets(f"[CPU]({url})") == [url]


def test_tree_and_raw_links_are_returned():
    tree = "https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge"
    raw = "https://raw.githubusercontent.com/e1-rahabok/agent-e2/main/ai-knowledge/x.yaml"
    assert targets(f"[a]({tree}) [b]({raw})") == [tree, raw]


def test_bare_site_and_download_are_returned():
    text = "[site](https://isvara.io) [slash](https://isvara.io/) [get](https://isvara.io/download)"
    assert targets(text) == ["https://isvara.io", "https://isvara.io/", "https://isvara.io/download"]


def test_article_address_is_not_returned():
    text = "[a](https://isvara.io/read/part-3/cpu-ready) [b](https://isvara.io/read/part-3/cpu-ready#average-of-worsts)"
    assert find(text) == []


def test_other_sites_and_other_agent_e2_files_are_not_returned():
    text = (
        "[a](https://example.com/ai-knowledge/x.md) "
        "[b](https://github.com/e1-rahabok/agent-e2/blob/main/README.md) "
        "[c](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/README.md) "
        "[d](relative/page.md)"
    )
    assert find(text) == []


def test_fenced_links_are_skipped_and_line_numbers_are_reported():
    text = "intro\n```\n[x](https://isvara.io)\n```\n[y](https://isvara.io/download)\n"
    assert find(text) == [(5, "https://isvara.io/download", "link to isvara.io that is not an article")]
