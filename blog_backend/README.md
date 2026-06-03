# Blog Backend

博客平台后端服务，基于 FastAPI + MySQL + Qdrant。

## 模块

- **用户系统** — 注册、登录、Token 认证
- **博客文章** — Markdown 发布、编辑、删除、分页浏览
- **RAG 知识库** — 文档解析入库、向量检索、知识库问答

## 启动

```bash
pip install -r requirements.txt
python init_db.py
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
