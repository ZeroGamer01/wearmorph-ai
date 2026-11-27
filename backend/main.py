
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="WearMorph AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "status": "online",
        "app": "WearMorph AI",
        "message": "Backend is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/generate")
async def generate(
    image: UploadFile = File(...),
    prompt: str = Form(...)
):
    if not image.content_type or not image.content_type.startswith("image/"):
        return {"error": "Please upload a valid image."}

    if not prompt.strip():
        return {"error": "Please enter a clothing description."}

    return {
        "status": "received",
        "message": "Image and prompt received successfully. AI model connection is pending."
    }
