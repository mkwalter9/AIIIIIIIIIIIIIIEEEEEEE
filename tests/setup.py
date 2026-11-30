import pytest
from db.connect import create_connection
from db.tables import GROCERIES


class TestDB:
    def __init__(self):
        self.conn = create_connection("test.db")
        self.setup_grocery_table()

    def setup_grocery_table(self):
        cur = self.conn.cursor()
        cur.execute(f"CREATE TABLE {GROCERIES}")
        self.conn.commit()

    def cleanup(self):
        cur = self.conn.cursor()
        tables = cur.execute("SELECT name FROM sqlite_master").fetchall()
        for table in tables:
            cur.execute(f"DROP TABLE {table[0]}")
        self.conn.commit()


@pytest.fixture
def testdb():
    testdb = TestDB()
    yield testdb.conn
    testdb.cleanup()