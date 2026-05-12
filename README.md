# PatternRoute：知识域约束型 AI 分层练习系统 🚀

PatternRoute 是一款面向“精准教学”的 AI 练习系统。与传统 AI 刷题不同，它采用**“人类定结构，AI 做诊断”**的模式，通过多智能体协作，帮助学生在既定的知识模型中稳定提升。

## 🌟 核心理念
- **知识域约束**：由人类预设知识图谱和分层题库（L1-L3），防止 AI 产生学术幻觉。
- **AI PK 机制**：做完题后必须通过 AI 的逻辑追问，验证真掌握还是靠运气。
- **动态实力分**：结合题目难度、正确率及 AI PK 表现，自动计算学习进度。

## 🛠️ 技术架构
- **大模型底层**：科大讯飞星火大模型 (iFlytek Spark Desk)
- **多智能体框架**：LangGraph (Stateful Multi-agent Orchestration)
- **前端交互**：Streamlit
- **向量检索**：ChromaDB + RAG

## 📂 项目结构
```text
pattern-route/
├── data/               # 存放题库 JSON 与知识点词条
├── agents/             # 多智能体逻辑代码 (Evaluator, Planner等)
├── utils/              # 讯飞 API 封装、数据处理工具
├── UI.py               # Streamlit 主程序入口
├── requirements.txt    # 依赖项
└── .env                # 环境变量 (需要自行创建并填写 API Key)