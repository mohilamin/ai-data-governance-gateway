from __future__ import annotations


def row_filter_for_department(department: str) -> str:
    return f"department = '{department}' where applicable"
