import velar
from pydantic import BaseModel
from typing import List

# 1. Define the application
app = velar.App("production-api-fastapi")

# 2. Define image with FastAPI + Uvicorn + Pydantic
image = (
    velar.Image.from_registry("python:3.11-slim")
    .pip_install("fastapi", "uvicorn", "pydantic", "torch", "transformers")
)

# Define data schema (Pydantic is the industry standard)
class QueryRequest(BaseModel):
    prompt: str
    max_tokens: int = 128

class QueryResponse(BaseModel):
    result: str
    status: str = "success"

# 3. Decorate the function as a Persistent Endpoint (Always-on)
# This guarantees zero latency for production users.
@app.endpoint(gpu="L4", image=image)
def predict(request: dict) -> dict:
    # Velar passes the JSON request to the function
    try:
        data = QueryRequest(**request)
        
        # Simulated inference logic
        result = f"Model generated: {data.prompt} with {data.max_tokens} tokens."
        
        return QueryResponse(result=result).model_dump()
    except Exception as e:
        return {"error": str(e), "status": "failed"}

# 4. Deployment and Testing
@app.local_entrypoint()
def main():
    print("🚀 Deploying Production API on Velar...")
    
    # Deploy (creates the Persistent Endpoint)
    app.deploy()

    # Test the endpoint remotely
    test_payload = {"prompt": "What is the future of AI?", "max_tokens": 256}
    print(f"📡 Sending request: {test_payload}")
    
    result = predict.remote(test_payload)
    print(f"✨ API Response: {result}")

if __name__ == "__main__":
    main()
