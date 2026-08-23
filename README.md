# 合同AI审查系统

基于 Flask + 本地大语言模型的合同智能审查系统。

用户上传 Word 合同后，系统自动提取合同内容，通过 AI 模型进行法律风险分析，并生成合同审查报告。

---

## 功能特点

- ✅ 支持 Word（.docx）合同上传
- ✅ 自动读取合同文本
- ✅ AI 自动分析合同风险
- ✅ 输出风险等级
- ✅ 提供风险问题说明
- ✅ 提供合同修改建议
- ✅ 自动生成 Word 审查报告
- ✅ Web 页面操作，无需命令行

---

## 系统架构

```
用户
 │
 │ 上传合同
 ▼
Flask Web 服务
 │
 ▼
合同文本解析
 │
 ▼
本地大语言模型（LLM）
 │
 ▼
法律风险分析
 │
 ▼
生成 Word 审查报告
```

---

## 项目结构

```
legal-ai-review
│
├── app.py                  # Flask Web服务入口
├── ai_review.py            # AI合同审查模块
├── contract_reader.py      # 合同文本读取
├── report.py               # Word报告生成
├── contract_ai_review.py   # 命令行审查入口
├── create_contract.py      # 测试合同生成
├── templates/
│   └── index.html          # Web页面
│
├── requirements.txt        # Python依赖
├── Dockerfile              # Docker配置
├── docker-compose.yml      # Docker启动配置
│
└── README.md
```

---

# 环境要求

## Python

推荐：

```
Python 3.10+
```

## AI模型服务

本项目使用 OpenAI API 格式接口。

支持：

- vLLM
- 其他兼容 OpenAI API 的本地模型服务

默认地址：

```
http://localhost:8000/v1
```

---

# 安装运行

## 1. 克隆项目

```bash
git clone https://github.com/inoriiiiii/legal-ai-review.git

cd legal-ai-review
```

---

## 2. 创建虚拟环境

Linux / macOS：

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Windows：

```powershell
python -m venv .venv

.venv\Scripts\activate
```

---

## 3. 安装依赖

```bash
pip install -r requirements.txt
```

---

# 配置模型地址

默认：

```
http://localhost:8000/v1
```

如果模型运行在其他服务器：

Linux：

```bash
export MODEL_URL=http://服务器地址:8000/v1
```

Windows PowerShell：

```powershell
$env:MODEL_URL="http://服务器地址:8000/v1"
```

---

# 启动项目

运行：

```bash
python3 app.py
```

启动成功：

```
Running on http://127.0.0.1:5000
```

浏览器打开：

```
http://127.0.0.1:5000
```

---

# 使用方法

## 1. 上传合同

支持：

```
.docx
```

格式合同文件。

---

## 2. 开始审查

系统会自动：

- 提取合同内容
- 调用 AI 模型分析
- 判断风险等级
- 输出风险问题
- 给出修改建议

---

## 3. 下载报告

审查完成后：

点击下载按钮即可生成：

```
合同AI审查报告.docx
```

---

# 命令行使用

除了 Web 页面，也支持命令行：

```bash
python3 contract_ai_review.py contract.docx
```

输出：

```
合同AI审查结果

风险等级：
高风险

风险问题：
...

修改建议：
...
```

同时生成：

```
合同AI审查报告.docx
```

---

# Docker运行

构建：

```bash
docker compose build
```

启动：

```bash
docker compose up
```

访问：

```
http://127.0.0.1:5000
```

---

# 技术栈

后端：

- Python
- Flask

AI：

- OpenAI API协议
- vLLM
- 大语言模型

文档处理：

- python-docx

部署：

- Docker

---

# 后续计划

- [ ] 法律知识库 RAG 增强
- [ ] 引用具体法律条文
- [ ] 合同风险位置高亮
- [ ] 多合同批量分析
- [ ] 用户账号系统
- [ ] 在线部署

---

# 免责声明

本项目用于合同辅助审查和学习研究。

AI 输出内容不能替代专业律师法律意见。

实际合同签署和法律事务处理，请咨询专业法律人士。
