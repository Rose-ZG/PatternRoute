# 讯飞星火接口封装模块

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatSparkLLM

# 加载 .env 文件
load_dotenv()

def get_spark_llm():
    """初始化并返回星火大模型实例"""
    return ChatSparkLLM(
        spark_app_id=os.getenv("IFLYTEK_SPARK_APP_ID"),
        spark_api_key=os.getenv("IFLYTEK_SPARK_API_KEY"),
        spark_api_secret=os.getenv("IFLYTEK_SPARK_API_SECRET"),
        spark_api_url=os.getenv("IFLYTEK_SPARK_API_URL"),
        spark_llm_domain=os.getenv("IFLYTEK_SPARK_LLM_DOMAIN"),
        streaming=True, # 开启流式输出
        temperature=0.3 # 降低温度，确保输出偏向严谨的教学风格
    )