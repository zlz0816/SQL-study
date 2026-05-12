def get_knowledge(keyword: str):
    """
    根据关键词返回 SQL 知识点解析内容
    """
    knowledge_base = {
        "SELECT": {
            "title": "SELECT 关键字",
            "category": "数据查询",
            "content": """
                <p>SELECT 是 MySQL 中用于从数据库表中查询数据的核心关键字。</p>
                <p><strong>基本语法：</strong></p>
                <p><code>SELECT 字段1, 字段2 FROM 表名;</code></p>
                <p><code>SELECT * FROM 表名;</code>（查询所有字段）</p>
                <p><strong>使用场景：</strong></p>
                <ul>
                    <li>查询指定字段：SELECT emp_name, salary FROM employees;</li>
                    <li>查询所有字段：SELECT * FROM departments;</li>
                    <li>带条件查询：SELECT * FROM employees WHERE dept_id = 1;</li>
                </ul>
            """,
            "examples": [
                "SELECT emp_name FROM employees;",
                "SELECT dept_id, dept_name FROM departments;",
                "SELECT * FROM employees WHERE salary > 10000;"
            ]
        },
        "FROM": {
            "title": "FROM 关键字",
            "category": "数据查询",
            "content": """
                <p>FROM 关键字用于指定查询数据的来源表。</p>
                <p><strong>基本语法：</strong></p>
                <p><code>SELECT 字段 FROM 表名;</code></p>
                <p><strong>使用场景：</strong></p>
                <ul>
                    <li>单表查询：SELECT * FROM employees;</li>
                    <li>多表连接查询：SELECT e.emp_name, d.dept_name FROM employees e JOIN departments d ON e.dept_id = d.dept_id;</li>
                </ul>
            """,
            "examples": [
                "SELECT salary FROM employees;",
                "SELECT * FROM departments WHERE location = 'A座3楼';"
            ]
        },
        "WHERE": {
            "title": "WHERE 关键字",
            "category": "条件筛选",
            "content": """
                <p>WHERE 关键字用于指定查询条件，过滤不需要的数据。</p>
                <p><strong>常用条件运算符：</strong></p>
                <ul>
                    <li>等于：=</li>
                    <li>大于/小于：> / <</li>
                    <li>大于等于/小于等于：>= / <=</li>
                    <li>不等于：!= 或 <></li>
                    <li>模糊查询：LIKE</li>
                    <li>范围查询：BETWEEN ... AND ...</li>
                </ul>
            """,
            "examples": [
                "SELECT * FROM employees WHERE dept_id = 1;",
                "SELECT * FROM employees WHERE salary > 10000 AND hire_date < '2021-01-01';"
            ]
        },
        "GROUP BY": {
            "title": "GROUP BY 分组",
            "category": "聚合分析",
            "content": """
                <p>GROUP BY 用于将数据按指定字段分组，通常与聚合函数配合使用。</p>
                <p><strong>基本语法：</strong></p>
                <p><code>SELECT 分组字段, 聚合函数() FROM 表名 GROUP BY 分组字段;</code></p>
                <p><strong>常用聚合函数：</strong> COUNT、AVG、SUM、MAX、MIN</p>
            """,
            "examples": [
                "SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;",
                "SELECT dept_id, AVG(salary) FROM employees GROUP BY dept_id;"
            ]
        },
        "ORDER BY": {
            "title": "ORDER BY 排序",
            "category": "结果排序",
            "content": """
                <p>ORDER BY 用于对查询结果进行排序。</p>
                <p><strong>基本语法：</strong></p>
                <p><code>SELECT ... FROM 表名 ORDER BY 字段 [ASC|DESC];</code></p>
                <p><strong>说明：</strong></p>
                <ul>
                    <li>ASC：升序（默认）</li>
                    <li>DESC：降序</li>
                </ul>
            """,
            "examples": [
                "SELECT * FROM employees ORDER BY salary DESC;",
                "SELECT * FROM employees ORDER BY dept_id ASC, salary DESC;"
            ]
        },
        "主键": {
            "title": "主键 (PRIMARY KEY)",
            "category": "数据库设计",
            "content": """
                <p>主键是用于唯一标识表中每条记录的字段或字段组合。</p>
                <p><strong>主键特性：</strong></p>
                <ul>
                    <li>唯一性</li>
                    <li>非空性</li>
                    <li>每个表只能有一个主键</li>
                </ul>
            """,
            "examples": [
                "emp_id（员工表主键）",
                "dept_id（部门表主键）"
            ]
        },
        "外键": {
            "title": "外键 (FOREIGN KEY)",
            "category": "数据库设计",
            "content": """
                <p>外键用于建立和强制两个表之间的链接，指向另一个表的主键。</p>
                <p><strong>示例：</strong></p>
                <p>employees.dept_id → departments.dept_id</p>
            """,
            "examples": [
                "employees.dept_id → departments.dept_id"
            ]
        },
        "聚合函数": {
            "title": "聚合函数",
            "category": "数据统计",
            "content": """
                <p>聚合函数用于对一组值进行计算并返回单个值。</p>
                <p><strong>常用聚合函数：</strong></p>
                <ul>
                    <li>COUNT()</li>
                    <li>AVG()</li>
                    <li>SUM()</li>
                    <li>MAX()</li>
                    <li>MIN()</li>
                </ul>
            """,
            "examples": [
                "SELECT COUNT(*) FROM employees;",
                "SELECT AVG(salary) FROM employees;"
            ]
        },
        "JOIN": {
            "title": "JOIN 连接查询",
            "category": "多表查询",
            "content": """
                <p>JOIN 用于从两个或多个表中基于关联字段查询数据。</p>
                <p><strong>常用连接类型：</strong></p>
                <ul>
                    <li>INNER JOIN</li>
                    <li>LEFT JOIN</li>
                    <li>RIGHT JOIN</li>
                </ul>
            """,
            "examples": [
                "SELECT e.emp_name, d.dept_name FROM employees e JOIN departments d ON e.dept_id = d.dept_id;",
                "SELECT e.emp_name, d.dept_name FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id;"
            ]
        }
    }

    keyword_upper = keyword.upper()

    mapping = {
        "ORDERBY": "ORDER BY",
        "GROUPBY": "GROUP BY",
        "PRIMARY KEY": "主键",
        "FOREIGN KEY": "外键",
        "分组函数": "聚合函数"
    }

    for alias, real in mapping.items():
        if alias in keyword_upper:
            keyword_upper = real

    return knowledge_base.get(keyword_upper)
