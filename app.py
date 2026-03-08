import streamlit as st

from utils.schemas import TravelRequest
from agents.planner import run_planner
from agents.generator import run_generator
from agents.rewriter import run_rewriter
from tools.budget_calculator import extract_budget_items, analyze_budget
from tools.itinerary_checker import check_itinerary
from tools.plan_optimizer import generate_optimization_suggestions
from rag.retriever import retrieve_context


st.set_page_config(page_title="TripCopilot", page_icon="✈️", layout="wide")

st.title("✈️ TripCopilot")
st.caption("一个基于 LLM + RAG + Tool Use 的旅行预算规划助手")


with st.sidebar:
    st.header("输入旅行需求")

    destination = st.text_input("目的地", value="Singapore")
    days = st.number_input("旅行天数", min_value=1, max_value=14, value=3, step=1)
    budget_rmb = st.number_input("总预算（RMB）", min_value=100, max_value=50000, value=3000, step=100)

    preferences_text = st.text_area(
        "偏好（用中文逗号分隔）",
        value="美食，城市观光，轻松行程"
    )
    constraints_text = st.text_area(
        "约束（用中文逗号分隔）",
        value="不要太贵的景点，每天不要太满"
    )

    run_button = st.button("生成旅行方案", type="primary")


def parse_text_list(text: str) -> list[str]:
    if not text.strip():
        return []
    return [item.strip() for item in text.replace("，", ",").split(",") if item.strip()]


if run_button:
    preferences = parse_text_list(preferences_text)
    constraints = parse_text_list(constraints_text)

    request = TravelRequest(
        destination=destination,
        days=days,
        budget_rmb=budget_rmb,
        preferences=preferences,
        constraints=constraints,
    )

    try:
        with st.spinner("正在进行任务拆解..."):
            planner_result = run_planner(request)

        query = (
            f"目的地：{request.destination}；"
            f"天数：{request.days}；"
            f"预算：{request.budget_rmb} RMB；"
            f"偏好：{', '.join(request.preferences)}；"
            f"约束：{', '.join(request.constraints)}"
        )

        with st.spinner("正在检索旅行知识库..."):
            retrieved_context = retrieve_context(query)

        with st.spinner("正在生成初版旅行计划..."):
            generator_result = run_generator(request)

        with st.spinner("正在分析预算..."):
            budget_items = extract_budget_items(generator_result)
            budget_report = analyze_budget(request.budget_rmb, budget_items)

        with st.spinner("正在检查行程节奏..."):
            itinerary_report = check_itinerary(generator_result, request)

        with st.spinner("正在生成优化建议..."):
            optimization_suggestions = generate_optimization_suggestions(
                generator_text=generator_result,
                request=request,
                budget_items=budget_items,
            )

        with st.spinner("正在生成优化后方案..."):
            rewritten_plan = run_rewriter(
                request=request,
                original_plan=generator_result,
                optimization_suggestions=optimization_suggestions,
            )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Planner 任务拆解")
            st.markdown(planner_result)

            st.subheader("2. RAG 检索结果")
            st.markdown(retrieved_context)

            st.subheader("3. 初版旅行计划")
            st.markdown(generator_result)

        with col2:
            st.subheader("4. 预算分析")
            st.text(budget_report)

            st.subheader("5. 行程检查")
            st.text(itinerary_report)

            st.subheader("6. 优化建议")
            st.text(optimization_suggestions)

            st.subheader("7. 优化后方案")
            st.markdown(rewritten_plan)

    except Exception as e:
        st.error(f"运行出错：{e}")
else:
    st.info("请在左侧填写旅行需求，然后点击“生成旅行方案”。")