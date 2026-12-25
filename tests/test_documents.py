from src.documents import chunk_text


def test_chunks_overlap():
    assert chunk_text("abcdefghij", size=4, overlap=1) == ["abcd", "defg", "ghij"]