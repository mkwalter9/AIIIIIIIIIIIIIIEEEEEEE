import os, sys
from typing import Tuple
from sqlite3 import Connection

def add_grocery_item(conn: Connection, item: Tuple):
    cur = conn.cursor()
    cur.execute("INSERT INTO groceries VALUES (?, ?, ?, ?, ?)", item)
    conn.commit()