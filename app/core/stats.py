"""
统计服务模块
用于记录问答次数、成功率、平均响应时间
"""

from datetime import date

# 内存级统计（课程设计级别，不依赖数据库）
STATS = {
    "today_count": 0,
    "success_count": 0,
    "total_response_time": 0,
    "last_date": str(date.today())
}


def record_query(success: bool, response_time_ms: int):
    """记录一次查询"""
    today = str(date.today())

    if STATS["last_date"] != today:
        # 新的一天，重置统计
        STATS["today_count"] = 0
        STATS["success_count"] = 0
        STATS["total_response_time"] = 0
        STATS["last_date"] = today

    STATS["today_count"] += 1
    if success:
        STATS["success_count"] += 1
    STATS["total_response_time"] += response_time_ms


def get_statistics():
    """获取当前统计结果"""
    accuracy = 0
    avg_time = 0

    if STATS["today_count"] > 0:
        accuracy = round(STATS["success_count"] / STATS["today_count"] * 100, 1)
        avg_time = round(STATS["total_response_time"] / STATS["today_count"])

    return {
        "today_count": STATS["today_count"],
        "success_count": STATS["success_count"],
        "accuracy_rate": accuracy,
        "avg_response_time_ms": avg_time,
        "date": STATS["last_date"]
    }
