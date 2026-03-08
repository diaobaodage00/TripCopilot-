# ✈️ TripCopilot

**TripCopilot** 是一个基于 **LLM + RAG + Tool Use + Workflow** 的旅行预算规划助手。
系统可以根据用户输入的旅行需求自动生成行程，并进行预算分析、行程检查和方案优化。

该项目展示了一个完整的 **LLM Agent Workflow**：

Planner → Retriever → Generator → Budget Tool → Checker → Optimizer → Rewriter

---

# 🚀 Demo

用户输入：

* Destination: Singapore
* Days: 3
* Budget: 3000 RMB
* Preferences: 美食，城市观光，轻松行程

系统输出：

* 初版旅行计划
* 预算拆分
* 行程节奏检查
* 自动优化建议
* 优化后旅行方案

示例界面：

![Demo](docs/demo_result.png)

---

# 🧠 System Architecture

系统流程：

User Request
↓
Planner (任务拆解)
↓
RAG Retriever (知识检索)
↓
Generator (生成行程)
↓
Budget Calculator (预算分析)
↓
Itinerary Checker (节奏检查)
↓
Plan Optimizer (生成优化建议)
↓
Rewriter (生成优化后方案)

---

# ✨ Features

### 1. Task Planning

自动解析用户需求并拆解规划任务。

### 2. Retrieval-Augmented Generation (RAG)

从本地旅行知识库中检索相关信息，提高生成质量。

### 3. Budget Analysis Tool

自动提取预算信息并分析是否超预算。

### 4. Itinerary Quality Checker

检查行程密度是否过高。

### 5. Plan Optimization

根据预算与节奏问题生成优化建议。

### 6. Plan Rewriting

根据优化建议生成更合理的旅行方案。

---

# 🛠 Tech Stack

* Python
* OpenAI / DeepSeek API
* LangChain
* FAISS
* Sentence Transformers
* Streamlit
* Pandas
* Pydantic

---

# 📂 Project Structure

trip-copilot/

agents/
planner.py
generator.py
rewriter.py

rag/
build_index.py
retriever.py

tools/
budget_calculator.py
itinerary_checker.py
plan_optimizer.py

data/
singapore_attractions.txt
singapore_food.txt
singapore_transport.txt

utils/
llm_client.py
schemas.py

app.py
main.py

---

# ⚡ Quick Start

### 1. Install dependencies

pip install -r requirements.txt

### 2. Configure API

Create `.env`

OPENAI_API_KEY=xxx
OPENAI_BASE_URL=https://api.deepseek.com
OPENAI_MODEL=deepseek-chat

### 3. Build RAG index

python rag/build_index.py

### 4. Run demo

streamlit run app.py

---

# 📌 Example Input

Destination: Singapore
Days: 3
Budget: 3000 RMB
Preferences: 美食，城市观光
Constraints: 不要太满

---

# 🔮 Future Work

* 支持实时地图 API
* 支持更多城市知识库
* 使用结构化 JSON 输出
* 引入多 Agent 协作
* 增加用户记忆系统
