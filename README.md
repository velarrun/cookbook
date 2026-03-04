# Velar Cookbook 👨‍🍳🔥

Bienvenido al repositorio oficial de ejemplos de **Velar**. Aquí encontrarás scripts y aplicaciones listas para producción que puedes desplegar en GPUs NVIDIA en segundos.

## ¿Qué es Velar?
Velar es el **'Vercel para Machine Learning'**. Te permite ejecutar cualquier workload de Python en GPUs de alta gama (A100, H100, L4) sin configurar Docker ni infraestructura.

- **70% más barato** que Modal o AWS.
- **Facturación por segundo** para Jobs Serverless.
- **Endpoints Persistentes** para APIs en producción con latencia cero.

## 📁 Ejemplos en este Cookbook

| Ejemplo | Descripción | GPU Recomendada |
|---------|-------------|-----------------|
| [`basic-inference/`](./basic-inference) | Despliegue de Llama 3 8B Instruct en una A100. | A100 |
| [`image-generation/`](./image-generation) | Generación de imágenes con Flux.1-dev. | A100 |
| [`production-api/`](./production-api) | Cómo crear una API de producción con FastAPI y Pydantic. | L4 / A10 |

## 🚀 Inicio Rápido

1. **Instalar el SDK:**
   ```bash
   pip install velar
   ```

2. **Configurar tu API Key:**
   Obtén tu llave en [velar.run](https://velar.run/dashboard/settings).
   ```bash
   export VELAR_API_KEY="tu_api_key"
   ```

3. **Ejecutar un ejemplo:**
   ```bash
   cd basic-inference
   python inference.py
   ```

---
Para más información visita [velar.run](https://velar.run) o lee nuestra [documentación oficial](https://docs.velar.run).
