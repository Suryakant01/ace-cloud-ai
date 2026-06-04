import uuid
from fastapi import FastAPI, UploadFile, File, BackgroundTasks
from app.database import create_job, update_job, get_job
from app.groq_service import summarize_text

app = FastAPI(title="Event-Driven Groq Summarizer")

def process_file_event(job_id: str, content: str):
    """This function runs in the background (simulating an Event Queue/Lambda)"""
    # 1. AI Summarization via Groq
    summary = summarize_text(content)
    # 2. Save result to DB
    update_job(job_id, summary)
    # (In a real enterprise, you would trigger an SNS Email notification here)

@app.post("/upload")
async def upload_document(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """Accepts a document and triggers an asynchronous processing event."""
    # Read file content
    content = await file.read()
    text_content = content.decode("utf-8")
    
    # Generate unique Job ID
    job_id = str(uuid.uuid4())
    create_job(job_id)
    
    # Trigger Event-Driven Background Task
    background_tasks.add_task(process_file_event, job_id, text_content)
    
    # Return immediately (Decoupled architecture)
    return {
        "message": "File uploaded successfully. AI processing started in the background.",
        "job_id": job_id,
        "status_url": f"/status/{job_id}"
    }

@app.get("/status/{job_id}")
def check_status(job_id: str):
    """Check if the background AI agent has finished."""
    return get_job(job_id)

# Run locally without Docker: uvicorn app.main:app --reload