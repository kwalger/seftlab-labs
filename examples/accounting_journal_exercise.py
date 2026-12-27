"""Accounting exercise template: a balanced journal entry.

Run: python3 examples/accounting_journal_exercise.py
"""

PROMPT_AR = "سجّل قيد شراء بضاعة نقدًا بقيمة 500 دينار ووازن القيد"


def check_journal(debit_total: float, credit_total: float) -> bool:
    """A journal entry is correct only when debits equal credits."""
    return round(debit_total, 2) == round(credit_total, 2) and debit_total > 0


if __name__ == "__main__":
    print(PROMPT_AR)
    # Debit: Inventory 500 / Credit: Cash 500
    assert check_journal(500, 500)
    assert not check_journal(500, 450)
    print("أحسنت! القيد متوازن: مدين المخزون 500 ودائن النقدية 500.")
