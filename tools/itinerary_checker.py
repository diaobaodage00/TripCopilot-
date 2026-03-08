import re
from typing import Dict, List
from utils.schemas import TravelRequest


def split_days(text: str) -> Dict[str, str]:
    """
    按 Day 1 / Day 2 / Day 3 切分生成结果
    """
    pattern = r"(Day\s*\d+[:：].*?)(?=Day\s*\d+[:：]|#\s*预算拆分|$)"
    matches = re.findall(pattern, text, flags=re.S)

    result = {}
    for block in matches:
        day_match = re.match(r"(Day\s*\d+)", block)
        if day_match:
            day_name = day_match.group(1)
            result[day_name] = block.strip()

    return result


def count_day_activities(day_text: str) -> int:
    """
    简单统计一天的活动数量。
    规则：统计“上午/中午/下午/晚上”这几个时间段里有内容的数量。
    """
    periods = ["上午", "中午", "下午", "晚上"]
    count = 0

    for period in periods:
        pattern = rf"-?\s*{period}[:：]\s*(.+)"
        match = re.search(pattern, day_text)
        if match:
            content = match.group(1).strip()
            if content and content not in ["无", "自由活动", "休息"]:
                count += 1

    return count


def get_relaxed_mode(request: TravelRequest) -> bool:
    """
    判断用户是否偏好轻松行程
    """
    all_text = " ".join(request.preferences + request.constraints)
    keywords = ["轻松", "不要太满", "不要太累", "休闲", "relaxed"]

    return any(keyword in all_text for keyword in keywords)


def check_itinerary(generator_text: str, request: TravelRequest) -> str:
    day_blocks = split_days(generator_text)

    if not day_blocks:
        return "行程检查结果：\n- 未能识别 Day 1 / Day 2 等结构，暂时无法自动检查行程密度。"

    relaxed_mode = get_relaxed_mode(request)

    if relaxed_mode:
        max_activities = 3
    else:
        max_activities = 4

    lines: List[str] = []
    lines.append("行程检查结果：")
    lines.append(f"- 检查模式：{'轻松行程模式' if relaxed_mode else '标准模式'}")
    lines.append(f"- 建议每日活动上限：{max_activities}")

    overloaded_days = []

    for day_name, day_text in day_blocks.items():
        activity_count = count_day_activities(day_text)
        lines.append(f"- {day_name} 活动时段数：{activity_count}")

        if activity_count > max_activities:
            overloaded_days.append((day_name, activity_count))

    if not overloaded_days:
        lines.append("- 状态：行程节奏基本合理，没有明显过满。")
    else:
        lines.append("- 状态：部分日期行程偏满。")
        for day_name, activity_count in overloaded_days:
            lines.append(f"  - {day_name} 超出建议上限，当前为 {activity_count} 个活动时段")
        lines.append("- 建议：减少高强度景点安排，留出用餐、休息或自由活动时间。")

    return "\n".join(lines)