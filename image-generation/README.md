# Flux.1-dev Image Generation on Velar 🎨

Este ejemplo demuestra cómo ejecutar **Flux.1-dev**, uno de los modelos de generación de imágenes más avanzados de 2024, en una GPU A100 usando Velar.

## ¿Por qué Flux en Velar?
Flux.1-dev es un modelo con 12B parámetros que requiere una cantidad significativa de VRAM (mínimo 24GB, recomendado 40GB+ para velocidad). 

- **Ahorro Masivo:** Mientras que otros proveedores cobran hasta $4/hr por una A100, en Velar la obtienes por **$2.09/hr**.
- **Serverless:** No necesitas configurar entornos CUDA complejos ni Dockerfiles gigantes. Solo escribe Python y Velar se encarga del resto.

## Requisitos previos
1. Instalar el SDK de Velar:
   ```bash
   pip install velar
   ```
2. Obtener tu API Key en [velar.run](https://velar.run/dashboard/settings) y configurarla:
   ```bash
   export VELAR_API_KEY="tu_api_key_aqui"
   ```
3. (Opcional) Aceptar los términos de Flux en Hugging Face y configurar tu token:
   ```bash
   export HF_TOKEN="tu_huggingface_token"
   ```

## Cómo ejecutarlo

Simplemente ejecuta el script de Python:
```bash
python inference.py
```

El script desplegará la función, generará una imagen de 1024x1024 y la guardará localmente como `output_flux.png`.

## Análisis de Costo Real
- **Costo A100 en Velar:** $2.09/hr ($0.000581/sec).
- **Tiempo de generación Flux (50 steps):** ~15-20 segundos.
- **Costo por imagen:** ~**$0.01** (vs ~$0.04 en Modal o SageMaker).

---
Explora más ejemplos en el [Velar Cookbook](https://github.com/velar-run/cookbook).
