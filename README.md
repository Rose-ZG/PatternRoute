# EduMind - 智学伴 🧠 
### 基于大模型的个性化分层教学智能体平台

**EduMind** 是一款面向“精准教学”与“自主学习”的 AI 智能体平台。它跳出了传统“一问一答”的聊天机器人模式，通过 **LangGraph** 多智能体编排技术，实现了“学生画像自动提取 -> 知识库精准检索 -> 启发式引导解答 -> 随堂实战演练”的完整教学闭环。

---

## ✨ 核心亮点

* **多智能体协同 (Multi-Agent Workflow)**：采用 LangGraph 编排技术，由调度智能体 (Orchestrator)、画像智能体 (ProfileAgent) 和 答疑智能体 (TutorAgent) 协同工作。
* **动态 6 维学生画像**：系统能够从对话中自动提取**专业背景、知识基础、学习目标、认知风格、学习节奏、易错点**，实现“千人千面”的个性化辅导。
* **高可靠 RAG 检索 (防幻觉)**：基于 ChromaDB 本地向量数据库。系统强制要求 AI 优先参考本地专业教材（如《数据结构核心秘籍》），有效杜绝大模型的学术幻觉。
* **“教-练-评”闭环**：AI 在解答后会自动生成结构化的**随堂小测**（选择题、代码填空），并提供即时的逻辑诊断反馈。
* **多模态交互**：基于 Streamlit 打造的分屏交互界面，左侧沉浸式对话，右侧实时展示动态画像与实战练习。

---

## 🛠️ 技术栈

* **大模型引擎**：科大讯飞星火认知大模型 (Spark 4.0 Ultra)
* **开发框架**：Python 3.11 + LangChain + LangGraph
* **前端交互**：Streamlit
* **向量库与嵌入**：ChromaDB + HuggingFace (text2vec-base-chinese)
* **数据结构**：JSON 结构化通信 + 绝对路径文件系统

---

## 📂 项目目录结构

```text
edumind/
├── app/
│   ├── agents/             # 智能体节点逻辑 (Orchestrator, Nodes, Graph)
│   ├── core/               # 星火大模型初始化封装
│   ├── models/             # 状态模型与画像结构定义
│   ├── services/           # RAG 检索服务逻辑
│   └── UI.py               # Streamlit 主程序入口
├── data/                   # 本地知识库 (.md 文档) 与向量数据库存储
├── .env                    # 敏感信息 (API Key) - 请根据模版自行创建
├── requirements.txt        # 依赖项清单
└── README.md               # 项目说明文档