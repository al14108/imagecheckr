import subprocess
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="ImageCheckr",
    description="Docker Image Vulnerability Scanner API",
    version="1.0.0"
)


class ScanRequest(BaseModel):
    image_name: str


@app.get("/")
async def root():
    return {
        "service": "ImageCheckr",
        "description": "Docker Image Vulnerability Scanner",
        "author": "Aleksandr Nikolsky",
        "github": "github.com/al14108",
        "usage": "POST /scan with JSON body: {\"image_name\": \"repository:tag\"}"
    }


@app.post("/scan")
async def scan_image(request: ScanRequest):
    image_name = request.image_name
    
    if not image_name:
        raise HTTPException(status_code=400, detail="image_name is required")
    
    try:
        result = subprocess.run(
            ["trivy", "image", "--format", "json", image_name],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode != 0:
            error_message = result.stderr if result.stderr else result.stdout
            
            if "not found" in error_message.lower() or "no such image" in error_message.lower():
                raise HTTPException(
                    status_code=404,
                    detail=f"Docker image '{image_name}' not found. Error: {error_message}"
                )
            else:
                raise HTTPException(
                    status_code=500,
                    detail=f"Trivy scan failed: {error_message}"
                )
        
        try:
            scan_result = json.loads(result.stdout)
            return {
                "status": "success",
                "image": image_name,
                "scan_result": scan_result
            }
        except json.JSONDecodeError:
            return {
                "status": "success",
                "image": image_name,
                "scan_result": result.stdout
            }
            
    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail=f"Scan timeout for image '{image_name}'. The scan took too long."
        )
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Trivy is not installed or not found in PATH"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error during scan: {str(e)}"
        )
