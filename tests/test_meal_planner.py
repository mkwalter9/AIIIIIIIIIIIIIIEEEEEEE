import os, sys
import pytest
from tests.setup import testdb
from meal_planner.stock import add_grocery_item

def test_add_grocery_item(testdb):
    item = ("Trader Joes", "Lemon Stuffed Olives", "2026-11-29", "2029-06-30", "fridge")
    add_grocery_item(testdb, item)
    cur = testdb.cursor()
    returned = cur.execute("SELECT * FROM groceries WHERE full_name='Lemon Stuffed Olives'").fetchone()
    assert returned == item
