from exercise import chunk_markdown

DOC = """# Leave

Intro words here.

## Parental

Request it within 30 days.

Send the form to HR.

## Sick

Call before nine.
"""


def test_paths_and_ids():
    chunks = chunk_markdown(DOC, 50)
    assert [c["path"] for c in chunks] == [["Leave"], ["Leave", "Parental"], ["Leave", "Sick"]]
    assert [c["id"] for c in chunks] == ["0-0", "1-0", "2-0"]


def test_paragraphs_are_packed_but_not_broken():
    parental = [c for c in chunk_markdown(DOC, 6) if c["path"][-1] == "Parental"]
    assert [c["text"] for c in parental] == ["Request it within 30 days.", "Send the form to HR."]
    assert [c["id"] for c in parental] == ["1-0", "1-1"]


def test_long_paragraph_with_overlap():
    text = " ".join(f"w{i}" for i in range(10))
    chunks = [c["text"].split() for c in chunk_markdown(text, 4, 1)]
    assert chunks == [["w0", "w1", "w2", "w3"], ["w3", "w4", "w5", "w6"], ["w6", "w7", "w8", "w9"]]


def test_no_text_is_lost():
    chunks = chunk_markdown(DOC, 3)
    joined = " ".join(c["text"] for c in chunks).split()
    assert joined == [w for l in DOC.splitlines() if not l.startswith("#") for w in l.split()]


def test_sibling_heading_replaces_path():
    assert chunk_markdown("# A\n## B\nx\n# C\ny", 5)[-1]["path"] == ["C"]


def test_code_fences_protect_comments():
    chunks = chunk_markdown("# Setup\n```\n# not a heading\nrun\n```", 50)
    assert len(chunks) == 1 and "# not a heading" in chunks[0]["text"]


def test_empty():
    assert chunk_markdown("", 5) == []
