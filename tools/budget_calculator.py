import re
from typing import Dict


def extract_budget_items(text: str) -> Dict[str, int]:
    """
    从生成结果中提取预算拆分。
    期望格式例如：
    住宿: 1200
    餐饮: 600
    交通: 200
    景点娱乐: 700
    预留费用: 300
    """
    patterns = {
        "住宿": r"住宿[:：]\s*(\d+)",
        "餐饮": r"餐饮[:：]\s*(\d+)",
        "交通": r"交通[:：]\s*(\d+)",
        "景点娱乐": r"景点娱乐[:：]\s*(\d+)",
        "预留费用": r"预留费用[:：]\s*(\d+)",
    }

    result = {}

    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            result[key] = int(match.group(1))
        else:
            result[key] = 0

    return result


def calculate_total_budget(budget_items: Dict[str, int]) -> int:
    return sum(budget_items.values())


def analyze_budget(user_budget: int, budget_items: Dict[str, int]) -> str:
    total_cost = calculate_total_budget(budget_items)
    diff = user_budget - total_cost

    lines = []
    lines.append("预算分析结果：")
    lines.append(f"- 用户总预算：{user_budget} RMB")
    lines.append(f"- 行程预计总花费：{total_cost} RMB")
    lines.append(f"- 住宿：{budget_items.get('住宿', 0)} RMB")
    lines.append(f"- 餐饮：{budget_items.get('餐饮', 0)} RMB")
    lines.append(f"- 交通：{budget_items.get('交通', 0)} RMB")
    lines.append(f"- 景点娱乐：{budget_items.get('景点娱乐', 0)} RMB")
    lines.append(f"- 预留费用：{budget_items.get('预留费用', 0)} RMB")

    if diff > 0:
        lines.append(f"- 状态：未超预算，还剩 {diff} RMB")
        lines.append("- 建议：可保留一定弹性预算，应对临时消费。")
    elif diff == 0:
        lines.append("- 状态：刚好卡住预算")
        lines.append("- 建议：建议再压缩一点餐饮或景点预算，提升安全边际。")
    else:
        lines.append(f"- 状态：超预算 {-diff} RMB")
        lines.append("- 建议：优先压缩住宿、景点娱乐或预留费用。")

    return "\n".join(lines)