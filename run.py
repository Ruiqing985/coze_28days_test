import streamlit as st
import requests
import time
import json
import pandas as pd
from datetime import datetime

# -------------------------------
# 配置
# -------------------------------
API_URL = "https://api.coze.cn/v1/workflow/stream_run"
TOKEN = "pat_f0YitGtjYkJR4XOAVBIdo3ynr1oOLFtOz5ljhB8bluTGTtpdLsaXyAWQDiuNFHEO"
WORKFLOW_ID = "7622552531986022427"
CLASS_ID = "39263"
START_DATE = "2025-12-19"
CONVERSATION_NAME = "Default"
USER_INPUT = ""
REQUEST_TIMEOUT = 60
SLEEP_INTERVAL = 0.5

# -------------------------------
# 状态
# -------------------------------
if "stopped" not in st.session_state:
    st.session_state.stopped = False

# -------------------------------
# 页面
# -------------------------------
st.set_page_config(page_title="28天自动化测试", layout="wide")
st.title("📅 28天 Coze 自动化测试工具")
st.divider()

# -------------------------------
# 输入
# -------------------------------
with st.container(border=True):
    st.subheader("⚙️ 任务配置")
    instance_id = st.text_input("🆔 instance_id", placeholder="例如：xxx123")
    col1, col2 = st.columns([3, 1])
    with col1:
        start_btn = st.button("🚀 开始执行", type="primary", use_container_width=True)
    with col2:
        stop_btn = st.button("⏹️ 停止", use_container_width=True)

days = list(range(-3, 25))

# -------------------------------
# 按钮
# -------------------------------
if stop_btn:
    st.session_state.stopped = True

# -------------------------------
# 执行
# -------------------------------
if start_btn and instance_id:
    st.session_state.stopped = False

    st.divider()
    st.subheader("🔁 执行进度")
    progress_bar = st.progress(0)
    status_text = st.empty()

    # 只记录执行状态
    result_table = []

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    for i, day in enumerate(days):
        if st.session_state.stopped:
            status_text.error("⏹️ 任务已停止")
            break

        # 更新进度
        progress_bar.progress((i + 1) / len(days))
        status_text.info(f"正在执行 Day {day}")

        payload = {
            "workflow_id": WORKFLOW_ID,
            "parameters": {
                "instance_id": instance_id,
                "current_day": day,
                "startDate": START_DATE,
                "classid": CLASS_ID,
                "CONVERSATION_NAME": CONVERSATION_NAME,
                "USER_INPUT": USER_INPUT
            }
        }

        with st.expander(f"📌 Day {day}", expanded=(i == 0)):
            try:
                with requests.post(API_URL, json=payload, headers=headers, stream=True, timeout=REQUEST_TIMEOUT) as response:
                    # 只消费流，不解析内容
                    for line in response.iter_lines():
                        pass
                st.success(f"Day {day} 已执行")
                result_table.append({"day": day, "status": "已执行"})
            except Exception as e:
                st.error(f"Day {day} 执行失败")
                result_table.append({"day": day, "status": "执行失败"})

        time.sleep(SLEEP_INTERVAL)

    # 最终汇总
    st.divider()
    st.subheader("📊 执行汇总")
    df = pd.DataFrame(result_table).sort_values("day").reset_index(drop=True)
    st.dataframe(df, use_container_width=True, hide_index=True)

    # 下载记录
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv = df.to_csv(index=False, encoding="utf-8-sig")
    st.download_button("📥 下载执行记录", csv, f"{instance_id}_执行记录_{ts}.csv", use_container_width=True)