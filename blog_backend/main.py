from fastapi import FastAPI
from routers import user, article, rag

app = FastAPI()


app.include_router(user.router, prefix="/api", tags=["用户"])
app.include_router(article.router, prefix="/api", tags=["文章"])
app.include_router(rag.router, prefix="/api", tags=["RAG文档"])


