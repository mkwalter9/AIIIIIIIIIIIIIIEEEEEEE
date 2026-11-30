import sqlite3

def create_connection(db_name: str):
    return sqlite3.connect(db_name)