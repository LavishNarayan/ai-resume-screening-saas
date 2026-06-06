from fastapi import FastAPI

app = FastAPI(title="AI Resume Screening SaaS")


@app.get("/")
def home():
    return {
        "message": "AI Resume Screening SaaS Running"
    }