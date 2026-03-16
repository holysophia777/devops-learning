from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World!", "status": "API is running!"}

@app.get("/about")
def about():
    return {"name": "My First API", "developer": "Holy Sophia", "server": "AWS EC2"}

@app.get("/health")
def health():
    return {"status": "healthy", "uptime": "running fine!"}

