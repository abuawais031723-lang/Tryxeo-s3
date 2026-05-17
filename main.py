from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import os

app = FastAPI()

class ScanRequest(BaseModel):
    niche: str

@app.post("/api/scan")
async def execute_global_live_internet_scan(request: ScanRequest):
    try:
        # 🔥 Direct Vercel Dashboard se Variable read ho raha hai
        gemini_key = os.environ.get("GEMINI_API_KEY")
        
        if not gemini_key:
            return {"success": False, "error": "System Exception: GEMINI_API_KEY not found in Vercel Environment."}
        
        gemini_endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
        
        system_instruction = (
            "You are TryXeo Engine. Locate 5 highly profitable long-tail keywords for the given market niche.\n"
            "Ground your search using active discussion logs specific to the current real-time year 2026.\n"
            "Format: * **[Keyword Node]** | Traffic Intensity: [Volume] | **Execution Strategy:** [1-Sentence aggressive plan]."
        )

        json_payload = {
            "contents": [{"parts": [{"text": f"Locate transactional niches for: {request.niche}"}]}],
            "systemInstruction": {"parts": [{"text": system_instruction}]},
            "tools": [{"googleSearch": {}}],
            "generationConfig": {"temperature": 0.15, "topP": 0.95}
        }

        async with httpx.AsyncClient(timeout=45.0) as client:
            response = await client.post(gemini_endpoint, headers={"Content-Type": "application/json"}, json=json_payload)
            response_data = response.json()

        if "candidates" in response_data:
            ai_data_output = response_data["candidates"][0]["content"]["parts"][0]["text"]
            return {"success": True, "payload": ai_data_output}
        else:
            return {"success": False, "error": "Upstream Gemini layer rejected payload or key is invalid."}

    except Exception as e:
        return {"success": False, "error": f"Critical server runtime break: {str(e)}"}