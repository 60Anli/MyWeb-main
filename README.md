# 个人博客平台 (Personal Blog Platform)

一个集成了博客内容管理、用户系统与 RAG 知识库问答的现代化全栈应用。项目采用前后端分离架构。

## 🚀 功能特性

### 1. 📝 博客系统
- 文章的发布、编辑、删除与查看。
- 支持 Markdown 格式编辑。
- 用户账户管理（注册、登录、个人主页）。

### 2. 🤖 RAG 知识库
- **文档解析**：上传 Markdown 文件，基于 AST 精准识别标题、代码块、表格等结构。
- **向量检索**：支持语义检索（Embedding）+ 关键词检索（BM25）+ 重排序（Reranker）。
- **知识库问答**：基于 LangGraph 的 RAG 流程，意图识别 → 查询重写 → 检索 → 生成回答，SSE 流式输出。

## 🛠️ 技术栈

### 后端 (Backend)
- **框架**: Python (FastAPI)
- **数据库**: MySQL + SQLAlchemy (ORM)
- **向量库**: Qdrant
- **RAG**: LangGraph + DeepSeek + DashScope Embedding/Reranker
- **工具**: Uvicorn, Pydantic

### 前端 (Frontend)
- **框架**: React + Vite
- **路由**: React Router DOM
- **Markdown**: react-markdown + remark-gfm
- **HTTP 客户端**: Axios

### 部署与运维 (DevOps)
- **容器化**: Docker, Docker Compose
- **反向代理**: Nginx

## 🏁 快速开始

### 方式一：Docker 一键启动（推荐）

确保本地已安装 Docker 和 Docker Compose。

在项目根目录准备 `.env`，可参考 `.env.example`。RAG 功能需要配置：

```env
DEEPSEEK_API_KEY=你的 DeepSeek Key
DASHSCOPE_API_KEY=你的阿里云百炼 Key
```

```bash
# 启动服务（后端 + 前端；MySQL 和 Qdrant 使用外部服务器）
docker-compose up --build -d
```

- **前端访问**: http://localhost
- **后端文档**: http://localhost:8001/docs
- **数据库**: 192.168.1.8:3306 (数据库: myapp, 用户: root)
- **向量库**: http://192.168.1.8:6333 (collection: MyBlog)

### 方式二：本地开发运行

#### 1. 启动后端

```bash
cd blog_backend

# 创建并激活虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
python init_db.py

# 启动服务
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端文档访问 `http://localhost:8000/docs`

#### 2. 启动前端

```bash
cd blog_frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务运行在 `http://localhost:5173`

## 📂 目录结构

```
.
├── blog_backend/        # 后端代码
│   ├── models/          # 数据库模型（User, Article, Comment, Tag）
│   ├── routers/         # API 路由（用户、文章、RAG）
│   ├── schemas/         # Pydantic 数据校验模型
│   ├── utils/           # 工具类（认证 Token）
│   ├── agent/rag/       # RAG 核心（解析、检索、排序、问答流水线）
│   ├── main.py          # 入口文件
│   └── dockerfile
├── blog_frontend/       # 前端代码
│   ├── src/             # React 源码
│   ├── nginx.conf       # Nginx 配置文件
│   └── dockerfile
├── docker-compose.yml   # 容器编排配置
└── README.md            # 项目文档
```

## 📝 许可证

[MIT](LICENSE)
