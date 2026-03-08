from typing import Dict
from utils.schemas import TravelRequest
from tools.budget_calculator import calculate_total_budget
from tools.itinerary_checker import split_days, count_day_activities, get_relaxed_mode


def generate_optimization_suggestions(
    generator_text: str,
    request: TravelRequest,
    budget_items: Dict[str, int]
) -> str:
    """
    根据预算与行程检查结果，生成规则化优化建议
    """
    lines = []
    lines.append("优化建议：")

    # 1. 预算检查
    total_cost = calculate_total_budget(budget_items)
    over_budget = total_cost - request.budget_rmb

    if over_budget > 0:
        lines.append(f"- 当前方案超预算 {over_budget} RMB。")
        lines.append("- 优先考虑压缩住宿、景点娱乐或预留费用。")

        if budget_items.get("景点娱乐", 0) > 500:
            lines.append("- 可尝试将部分付费景点替换为免费城市步行、滨水区散步或公共公园活动。")

        if budget_items.get("住宿", 0) > request.budget_rmb * 0.4:
            lines.append("- 当前住宿占比偏高，可考虑降低酒店档次或选择交通更便利但性价比更高的区域。")
    else:
        lines.append("- 当前方案预算基本可控，无需大幅压缩成本。")

    # 2. 行程节奏检查
    relaxed_mode = get_relaxed_mode(request)
    max_activities = 3 if relaxed_mode else 4

    day_blocks = split_days(generator_text)
    overloaded_found = False

    for day_name, day_text in day_blocks.items():
        activity_count = count_day_activities(day_text)
        if activity_count > max_activities:
            overloaded_found = True
            lines.append(
                f"- {day_name} 当前安排了 {activity_count} 个活动时段，超过建议上限 {max_activities}。"
            )
            lines.append(f"- 建议精简 {day_name} 的晚间或下午活动，保留更核心的体验。")

    if not overloaded_found:
        lines.append("- 当前行程节奏整体合理，无明显过满日期。")

    # 3. 用户偏好修正
    preference_text = " ".join(request.preferences).lower()

    if "美食" in preference_text:
        lines.append("- 用户偏好美食体验，可保留 1 至 2 个代表性餐饮安排，但避免高频高价餐厅造成预算压力。")

    if "城市观光" in preference_text:
        lines.append("- 用户偏好城市观光，可优先保留步行友好、交通便利的城市地标与街区路线。")

    lines.append("- 优化后的方案应继续保持结构清晰，并输出新的预算拆分。")

    return "\n".join(lines)