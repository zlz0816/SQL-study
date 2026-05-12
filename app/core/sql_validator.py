import re

class SQLValidator:
    def __init__(self):
        self.fix_rules = [
            {"regex": r"\bROM\b", "replace": "FROM", "error": "拼写错误：ROM → FROM"},
            {"regex": r"\bWHR\b", "replace": "WHERE", "error": "拼写错误：WHR → WHERE"},
            {"regex": r"\bORDERBY\b", "replace": "ORDER BY", "error": "语法错误：ORDERBY → ORDER BY"},
            {"regex": r"\bGROUPBY\b", "replace": "GROUP BY", "error": "语法错误：GROUPBY → GROUP BY"},
            {"regex": r"SELECT\s+FROM", "replace": "SELECT * FROM", "error": "SELECT 与 FROM 之间漏写字段"}
        ]

        self.field_map = {
            "姓名": "emp_name",
            "工资": "salary",
            "部门": "dept_name",
            "员工表": "employees",
            "部门表": "departments"
        }

    def validate_and_fix(self, sql: str):
        original = sql
        error_msg = ""
        is_valid = True

        for rule in self.fix_rules:
            if re.search(rule["regex"], sql, re.IGNORECASE):
                is_valid = False
                error_msg = rule["error"]
                sql = re.sub(rule["regex"], rule["replace"], sql, flags=re.IGNORECASE)

        for wrong, correct in self.field_map.items():
            if wrong in sql:
                is_valid = False
                error_msg = f"{wrong} → {correct}"
                sql = sql.replace(wrong, correct)

        return {
            "original": original,
            "fixed": sql,
            "valid": is_valid,
            "error": error_msg
        }
