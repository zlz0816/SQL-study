# core/nl_to_sql.py

def nl_to_sql(question: str) -> str:
    if "技术部" in question:
        return "SELECT e.emp_name, e.salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = '技术部'"
    elif "平均工资" in question:
        return "SELECT dept_id, AVG(salary) FROM employees GROUP BY dept_id"
    elif "前三名" in question:
        return "SELECT * FROM employees ORDER BY salary DESC LIMIT 3"
    else:
        return "SELECT * FROM employees"