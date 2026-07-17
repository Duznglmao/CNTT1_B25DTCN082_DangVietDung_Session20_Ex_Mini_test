from fastapi import FastAPI
import uvicorn
from core import Base, engine
from routers import student_router

app = FastAPI(title="Mini_test", version="test")
Base.metadata.create_all(bind=engine)


app.include_router(student_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
 