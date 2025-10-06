from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import ollama
import re

app = FastAPI()

# Serve static and template files
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Function to check if query is data science related
def is_data_science_query(question: str) -> bool:
    keywords = [
        "data", "machine learning", "deep learning", "python", "pandas", "numpy",
        "regression", "classification", "neural network", "ai", "artificial intelligence",
        "statistics", "matplotlib", "eda", "dataframe", "visualization", "model",
        "feature", "sklearn", "keras", "tensorflow", "nlp", "clustering"
    ]
    question_lower = question.lower()
    return any(re.search(rf"\b{kw}\b", question_lower) for kw in keywords)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/ask")
async def ask_question(request: Request):
    data = await request.json()
    question = data.get("question", "")

    if not is_data_science_query(question):
        return JSONResponse({"answer": "🤖 I can only help with Data Science related questions."})

    # Few-shot context prompt
    context = """
You are an expert Data Science assistant.
You must answer ONLY questions related to Data Science topics such as Machine Learning, AI, Python, Data Analysis, Statistics, Visualization, etc.
If a question is unrelated, respond exactly with: "🤖 I can only help with Data Science related questions."
"""
    prompt = f"{context}\nUser: {question}\nAssistant:"

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}],
    )

    return JSONResponse({"answer": response["message"]["content"]})
