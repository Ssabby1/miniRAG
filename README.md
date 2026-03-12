# AI Intern Day1 - FastAPI Mini Project

一个用于练习 AI 应用开发的轻量后端项目，包含基础接口、聊天接口和简单的文档问答流程。

## 项目功能

- 数学工具接口：`/square`、`/add`、`/repeat`、`/power`
- 聊天接口：`/chat`
- 文档上传：`/upload`（仅支持 `.txt`）
- 基于文档分块的问答：`/chat_with_file`

## 技术栈

- Python 3.10+
- FastAPI
- Uvicorn
- OpenAI Python SDK
- python-dotenv

## 项目结构

```text
ai_intern_day1/
├─ app/
│  ├─ main.py
│  ├─ routers/
│  │  ├─ math.py
│  │  ├─ chat.py
│  │  └─ upload.py
│  ├─ schemas/
│  │  └─ request.py
│  └─ services/
│     ├─ llm.py
│     ├─ retriever.py
│     └─ document_store.py
├─ test/
├─ .env.example
├─ .gitignore
├─ requirements.txt
└─ README.md
```

## 快速开始

1. 创建并激活虚拟环境

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. 安装依赖

```bash
pip install -r requirements.txt
```

3. 配置环境变量

```bash
copy .env.example .env
```

编辑 `.env`，填入你自己的配置：

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

4. 启动服务

```bash
uvicorn app.main:app --reload
```

5. 打开 API 文档

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

## API 示例

### 1) 聊天接口

`POST /chat`

请求体：

```json
{
  "message": "你好，请介绍一下你自己"
}
```

返回示例：

```json
{
  "answer": "..."
}
```

### 2) 上传文档

`POST /upload`

- 使用 `multipart/form-data`
- 字段名：`file`
- 仅支持 `.txt`

返回示例：

```json
{
  "filename": "demo.txt",
  "content_type": "text/plain",
  "preview": "文档前 200 字...",
  "chunk_count": 8,
  "message": "上传成功并完成分块"
}
```

### 3) 文档问答

`POST /chat_with_file`

请求体：

```json
{
  "question": "这份文档的核心观点是什么？"
}
```

返回示例：

```json
{
  "question": "这份文档的核心观点是什么？",
  "answer": "...",
  "retrieved_chunks": ["...", "..."],
  "chunk_count": 8
}
```

## 项目亮点

- 从 0 搭建 FastAPI 服务并完成多路由拆分
- 接入 LLM API，实现基础聊天能力
- 完成“上传文本 -> 切分 -> 检索 -> 生成回答”的最小 RAG 流程
- 使用 `.env` 管理敏感配置，具备基本工程化意识

## 已知限制

- 检索逻辑较简单，基于字符重合打分，准确率有限
- 文档存储为内存变量，服务重启后会丢失
- 当前仅支持 `.txt` 文档

## Roadmap

- [ ] 增加向量检索（embedding + 向量库）
- [ ] 支持 PDF/Markdown 文档解析
- [ ] 增加更完善的异常处理和日志
- [ ] 增加单元测试与接口测试
- [ ] 增加 Docker 部署方式

## GitHub 上传前检查

1. 确认 `.env` 不会被提交（已在 `.gitignore` 中配置）
2. 执行 `git status` 检查待提交文件
3. 如果任何真实 API Key 曾暴露，先去服务商后台重置 Key

## 版本记录

- `v0.1.0`：完成基础路由、聊天接口、文本上传与简单文档问答

