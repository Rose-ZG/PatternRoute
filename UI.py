import streamlit as st
import time

#Demo版本
#页面配置
st.set_page_config(page_title="PatternRoute - 知识域约束练习系统", layout="wide")

#(实际应从 JSON 加载)
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'score' not in st.session_state:
    st.session_state.score = 75

#模拟卡片状态
cards = [
    {"name": "基础题集", "status": "red", "desc": "强制入口"},
    {"name": "做功判断", "status": "blue", "desc": "训练中"},
    {"name": "研究对象", "status": "gray", "desc": "未解锁"},
    {"name": "能量方程", "status": "gray", "desc": "未解锁"}
]

#自定义CSS样式
st.markdown("""
    <style>
    .card {
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 10px;
        color: white;
        font-weight: bold;
    }
    .card-red { background-color: #ff4b4b; border: 2px solid #a00; }
    .card-blue { background-color: #007bff; border: 2px solid #0056b3; }
    .card-gray { background-color: #6c757d; opacity: 0.5; }
    .card-green { background-color: #28a745; }
    </style>
""", unsafe_allow_html=True)

#顶部：横向卡片流
st.subheader("📍 学习路径：大学物理 - 能量专题")
cols = st.columns(len(cards))
for i, card in enumerate(cards):
    with cols[i]:
        style_class = f"card card-{card['status']}"
        st.markdown(f'<div class="{style_class}">{card["name"]}<br><small>{card["desc"]}</small></div>',
                    unsafe_allow_html=True)

st.divider()

#主内容区
left_col, right_col = st.columns([1, 1])

with left_col:
    st.markdown("### 📝 当前挑战：L1 基础应用题")
    st.info(
        "**题目 001**：一个质量为 m 的物体在水平恒力 F 作用下沿曲线运动，已知位移大小为 s，力与初速度方向夹角为 θ，求力 F 做的功。")

    user_ans = st.text_area("在此输入你的答案解析：", placeholder="请写出你的思考过程...")
    if st.button("提交答案并开始 AI PK"):
        if user_ans:
            st.session_state.messages.append({"role": "user", "content": user_ans})
            # 模拟 AI 逻辑
            st.session_state.messages.append({
                "role": "assistant",
                "content": "回答收到了。针对这道题，我需要追问你一个关键点：**在这个过程中，你确定的研究对象是谁？F 作用的点位移与物体的质心位移一致吗？**"
            })
        else:
            st.warning("请先输入答案")

with right_col:
    st.markdown("### 🤖 AI PK 诊断中心")
    #聊天窗口展示
    chat_container = st.container(height=400)
    for msg in st.session_state.messages:
        with chat_container.chat_message(msg["role"]):
            st.write(msg["content"])

    if prompt := st.chat_input("回答 AI 的追问..."):
        with chat_container.chat_message("user"):
            st.write(prompt)
        #这里后续接入星火大模型接口
        with chat_container.chat_message("assistant"):
            response = "分析得不错。根据你的回答，你的【研究对象选择】掌握度为 90%，但【位移对象判断】尚不稳定。系统建议：继续推一题 L1 专项练习。"
            st.write(response)

#侧边栏：状态面板
with st.sidebar:
    st.title("📊 个人战报")
    st.metric("当前实力分", f"{st.session_state.score}", "+5")

    st.write("---")
    st.write("🎯 **知识点掌握度**")
    st.progress(0.85, text="做功正负判断")
    st.progress(0.40, text="研究对象选择")
    st.progress(0.20, text="位移对象判断")

    if st.button("重置 Demo"):
        st.session_state.messages = []
        st.rerun()