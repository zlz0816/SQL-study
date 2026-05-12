import re
from app.data.mock_data import mock_data

def execute_mock_sql(sql: str):
    sql = sql.lower()

    table_match = re.search(r"from (\w+)", sql)
    if not table_match:
        raise ValueError("缺少 FROM 子句")

    table = table_match.group(1)
    data = mock_data.get(table, [])

    where_match = re.search(r"where (.+)", sql)
    if where_match:
        cond = where_match.group(1)
        data = [row for row in data if eval(cond, {}, row)]

    select_match = re.search(r"select (.+?) from", sql)
    fields = select_match.group(1).strip()

    if fields != "*":
        field_list = [f.strip() for f in fields.split(",")]
        data = [{f: row[f] for f in field_list if f in row} for row in data]

    return data
