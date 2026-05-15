#Demo版本

import streamlit as st
from langchain_core.messages import HumanMessage
from app.agents.graph import edumind_app

st.set_page_config(page_title="EduMind - AI 个性化学习", layout="wide")

# 初始化Session状态
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "user_demo_001"
if "messages" not in st.session_state:
    st.session_state.messages = []
if "profile" not in st.session_state:
    st.session_state.profile = {
        "knowledge_base": "", "cognitive_style": "", "learning_goal": "",
        "weak_points": "", "learning_pace": "", "academic_background": ""
    }

left_col, right_col = st.columns([2, 1])

#左边交流区
with left_col:
    st.title("🧠 EduMind - 智学伴")
    st.caption("基于 LangGraph 与星火大模型的智能教学工作流")

    # 展示历史消息
    chat_container = st.container(height=500)
    for msg in st.session_state.messages:
        with chat_container.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 用户输入处理
    if prompt := st.chat_input("说点你的学习目标，或者问个算法问题..."):
        #页面立即回显
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container.chat_message("user"):
            st.markdown(prompt)

        #构造图输入状态
        initial_state = {
            "messages": [HumanMessage(content=prompt)],
            "profile": st.session_state.profile
        }

        #运行LangGraph
        with chat_container.chat_message("assistant"):
            with st.spinner("多智能体思考中..."):
                config = {"configurable": {"thread_id": st.session_state.thread_id}}
                #运行图
                final_state = edumind_app.invoke(initial_state, config)

                st.session_state.profile = final_state.get("profile", {})
                st.session_state.current_quiz = final_state.get("current_quiz", None)

                ai_response = final_state["messages"][-1].content
                st.markdown(ai_response)
                st.session_state.messages.append({"role": "assistant", "content": ai_response})
                st.rerun()  #强制刷新页面显示新题目
#学生画像分析区
with right_col:
    st.subheader("👤 动态学生 6 维画像")
    st.info("智能体将通过对话自动抽取并更新此画像")

    profile = st.session_state.profile
    st.text_input("📚 知识基础", value=profile.get("knowledge_base", ""), disabled=True)
    st.text_input("🎯 学习目标", value=profile.get("learning_goal", ""), disabled=True)
    st.text_input("⏱️ 学习节奏", value=profile.get("learning_pace", ""), disabled=True)
    st.text_input("🎓 专业背景", value=profile.get("academic_background", ""), disabled=True)
    st.text_input("🧩 认知风格", value=profile.get("cognitive_style", ""), disabled=True)
    st.text_input("⚠️ 易错知识点", value=profile.get("weak_points", ""), disabled=True)

#右侧练习区
with right_col:
    st.divider()
    st.subheader("📝 随堂实战")

    if "current_quiz" in st.session_state and st.session_state.current_quiz:
        quiz = st.session_state.current_quiz

        with st.container(border=True):
            st.markdown(f"**{quiz['question']}**")

            if quiz['type'] == 'choice':
                #选择题渲染
                user_choice = st.radio("请选择正确答案：", quiz['options'], index=None, key="quiz_radio")

                if st.button("提交答案", key="submit_choice"):
                    if user_choice:
                        #获取选项
                        user_ans_letter = user_choice.split('.')[
                            0].strip().upper() if '.' in user_choice else user_choice.strip().upper()
                        target_ans = quiz['answer'].strip().upper()
                        target_ans_letter = target_ans.split('.')[0].strip() if '.' in target_ans else target_ans

                        is_correct = (user_choice == quiz['answer']) or \
                                     (user_ans_letter == target_ans_letter) or \
                                     (target_ans in user_choice)

                        if is_correct:
                            st.success(f"🎯 太棒了！回答正确。\n\n**解析**：{quiz['explanation']}")
                            st.balloons()
                        else:
                            st.error(
                                f"❌ 差一点点，再想想！\n\n**你的选择**：{user_choice}\n\n**正确答案**：{quiz['answer']}")
                            st.info(f"💡 **解析**：{quiz['explanation']}")
                    else:
                        st.warning("请先选择一个选项再提交哦！")

            elif quiz['type'] == 'code':
                #代码填空渲染
                st.code("# 请补全缺失部分\n" + quiz['question'])
                user_code = st.text_input("在此输入缺失的代码：", key="quiz_code_input")

                if st.button("运行验证", key="submit_code"):
                    #代码匹配：去除空格和末尾分号，转小写对比
                    clean_user = user_code.strip().lower().replace(";", "")
                    clean_target = quiz['answer'].strip().lower().replace(";", "")

                    if clean_user == clean_target:
                        st.balloons()
                        st.success(f"💻 代码跑通了！\n\n**解析**：{quiz['explanation']}")
                    else:
                        st.warning(f"逻辑似乎还有点小瑕疵。\n\n**建议答案**：`{quiz['answer']}`")
                        st.info(f"💡 **解析**：{quiz['explanation']}")

        #提供一个清除题目的按钮
        if st.button("关闭练习", use_container_width=True):
            st.session_state.current_quiz = None
            st.rerun()

    else:
        st.write("暂无待办练习。去向 AI 老师提个问吧！")