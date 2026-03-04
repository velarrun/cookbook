import velar
from pydantic import BaseModel
from typing import List

# 1. Definimos la aplicación
app = velar.App("production-api-fastapi")

# 2. Imagen con FastAPI + Uvicorn + Pydantic
image = (
    velar.Image.from_registry("python:3.11-slim")
    .pip_install("fastapi", "uvicorn", "pydantic", "torch", "transformers")
)

# Definimos el esquema de datos (Pydantic es el estándar)
class QueryRequest(BaseModel):
    prompt: str
    max_tokens: int = 128

class QueryResponse(BaseModel):
    result: str
    status: str = "success"

# 3. Decoramos la función como un Endpoint Persistente (Always-on)
# Esto garantiza latencia cero para usuarios de producción.
@app.endpoint(gpu="L4", image=image)
def predict(request: dict) -> dict:
    # Velar pasa el request JSON a la función
    # Aquí puedes usar la lógica de validación de FastAPI o Pydantic
    try:
        data = QueryRequest(**request)
        
        # Simulación de inferencia
        result = f"Model generated: {data.prompt} with {data.max_tokens} tokens."
        
        return QueryResponse(result=result).model_dump()
    except Exception as e:
        return {"error": str(e), "status": "failed"}

# 4. Despliegue y prueba
@app.local_entrypoint()
def main():
    print("🚀 Desplegando API de Producción en Velar...")
    
    # Desplegar (crea el Persistent Endpoint)
    app.deploy()

    # Probar el endpoint remotamente
    test_payload = {"prompt": "What is the future of AI?", "max_tokens": 256}
    print(f"📡 Enviando request: {test_payload}")
    
    result = predict.remote(test_payload)
    print(f"✨ Respuesta de la API: {result}")

if __name__ == "__main__":
    main()
