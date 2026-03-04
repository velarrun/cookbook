# Production API with FastAPI & Velar 🚀

Este ejemplo muestra cómo transformar una lógica de inferencia en una **API de producción persistente** con validación de datos usando FastAPI y Pydantic.

## Diferencia: Serverless Job vs. Persistent Endpoint

- **Serverless Job (`@app.function`):** Ideal para scripts, experimentos o procesamiento batch. Pagas solo por segundo mientras corre.
- **Persistent Endpoint (`@app.endpoint`):** Ideal para servicios integrados en apps de producción. La instancia está **Always-on**, garantizando latencia cero (sin cold starts).

## Cómo ejecutarlo

```bash
python main.py
```

## Características
- **Pydantic Validation:** Estructura tus requests y responses de forma profesional.
- **Always-on:** Velar mantiene la GPU activa para tu servicio.
- **Custom Images:** Construimos la imagen con `fastapi` y `uvicorn` automáticamente por ti.
