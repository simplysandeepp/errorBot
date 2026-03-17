from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from .error_detector import detect_errors
from .rag_retriever import retrieve_relevant_context
from .response_builder import build_response

app = FastAPI(title="errorBot API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    code: str
    question: str = ""

@app.get("/")
async def root():
    return {"message": "errorBot API is running"}

@app.post("/analyze-code")
async def analyze_code(request: AnalysisRequest):
    try:
        # 1. Detect language and heuristic errors
        detected = detect_errors(request.code)
        
        # 2. Retrieve relevant context from knowledge base (filtered by language)
        context = retrieve_relevant_context(request.code, request.question, detected.get("language"))
        
        # 3. Build final explanation
        explanation = build_response(detected, context, request.code, request.question)
        
        return {
            "explanation": explanation,
            "language": detected.get("language"),
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
