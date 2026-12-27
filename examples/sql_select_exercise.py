"""SQL exercise template: first SELECT with a WHERE filter (SQLite, in-memory).

Run: python3 examples/sql_select_exercise.py
"""

import sqlite3

PROMPT_AR = "اعرض أسماء العملاء من مدينة عمّان فقط من جدول customers"


def run_learner_query(sql: str) -> list[tuple]:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER, name TEXT, city TEXT)")
    conn.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)",
        [(1, "سارة", "عمّان"), (2, "عمر", "الزرقاء"), (3, "ليان", "عمّان")],
    )
    rows = conn.execute(sql).fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    print(PROMPT_AR)
    rows = run_learner_query("SELECT name FROM customers WHERE city = 'عمّان'")
    print(rows)
    assert rows == [("سارة",), ("ليان",)]
    print("أحسنت! استخرجت عملاء عمّان فقط.")
