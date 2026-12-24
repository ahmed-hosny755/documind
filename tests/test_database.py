from src.database import get_history, init_db, save_query


def test_save_and_read(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    save_query("q", "a", ["https://example.com"], db_name=db)
    assert get_history(db_name=db) == [("q", "a", ["https://example.com"])]
