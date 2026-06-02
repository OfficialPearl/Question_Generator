from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

app = FastAPI()

# -----------------------------
# STATIC FILES
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)

# -----------------------------
# TEMPLATES
# -----------------------------
templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)

# -----------------------------
# QUESTION GENERATOR
# -----------------------------
def generate_questions(subject, topic):
    questions = []

    for i in range(1, 21):
        questions.append(
            f"{i}. Explain {topic} in {subject} with examples and applications."
        )

    return questions

# -----------------------------
# HOME PAGE
# -----------------------------
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "questions": None
        }
    )

# -----------------------------
# GENERATE QUESTIONS
# -----------------------------
@app.post("/generate", response_class=HTMLResponse)
async def generate(
        request: Request,
        name: str = Form(...),
        subject: str = Form(...),
        topic: str = Form(...)
):

    questions = generate_questions(subject, topic)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "name": name,
            "subject": subject,
            "topic": topic,
            "questions": questions
        }
    )