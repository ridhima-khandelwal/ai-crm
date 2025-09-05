
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import subprocess, sys, os

from .chains import get_conversational_chain, run_generation
from .utils import extract_files, write_output_files

app = FastAPI(title="AI CRM Generator", version="1.0")

class GenerateRequest(BaseModel):
    domain: str = Field(..., examples=["freelancers", "real_estate", "healthcare", "ecommerce", "education"])
    entities: Optional[List[str]] = Field(default=None, examples=[["Clients","Projects","Invoices","TimeEntries"]])
    features: Optional[List[str]] = Field(default=None, examples=[["CRUD","Search","Pagination"]])

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

conversational_chains = {}

@app.post("/kb/rebuild")
def kb_rebuild():
    try:
        completed = subprocess.run([sys.executable, "-m", "app.ingest"], check=True, capture_output=True, text=True)
        return {"ok": True, "stdout": completed.stdout}
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=e.stderr)

@app.post("/generate")
def generate(req: GenerateRequest):
    try:
        # Call the chain
        text = run_generation(req.domain, req.entities, req.features)
        # Try to parse files
        files = extract_files(text)
        outputs_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "outputs"))
        out_dir = None
        count = 0

        if files:
            out_dir = write_output_files(req.domain, files, outputs_root=outputs_root)
            count = len(files)

        return {
            "ok": True if files else False,
            "files_written_to": out_dir,
            "count": count,
            "raw_output": text.strip()[:5000] 
        }
    except Exception as ex:
        raise HTTPException(status_code=500, detail=str(ex))
    

@app.post("/chat")
def chat(req: ChatRequest):
    try:
        conv_id = req.conversation_id or "default"
        if conv_id not in conversational_chains:
            conversational_chains[conv_id] = get_conversational_chain()

        chain = conversational_chains[conv_id]
        result = chain.invoke({"query": req.message})
        response = result.get("result")


        files = extract_files(response)
        if files:
            domain = req.message.lower().split("for")[1].strip() if "for" in req.message.lower() else "unknown"
            out_dir = write_output_files(domain, files)
            return {"response": response, "files_written_to": out_dir, "conversation_id": conv_id}

        return {"response": response, "conversation_id": conv_id}
    except Exception as ex:
        raise HTTPException(status_code=500, detail=str(ex))


