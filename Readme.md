# 📅 28天 Coze 自动化测试工具

一键自动执行 Coze 工作流 28 天测试，实时展示分数、生成统计报表、支持 CSV 导出。

## ✨ 功能特性
- 🚀 自动循环执行 -3 ~ 24 共 28 天测试用例
- 📊 实时展示每日执行日志、平均得分
- 📈 自动计算 28 天总平均分
- 📥 一键导出测试结果 CSV 文件
- 🎨 现代清爽界面，日志自动折叠，页面不杂乱
- 🔐 敏感信息（Token）页面输入，不硬编码，安全可Git

## 🛠️ 环境准备
### 1. 创建虚拟环境（推荐）
```bash
# 创建虚拟环境
conda create -n coze_test python=3.10
# 激活环境
conda activate coze_test

# 安装依赖
pip install streamlit requests pandas

# 运行方面
streamlit run run.py
