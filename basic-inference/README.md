# Llama 3 Inference on Velar 🚀

Este ejemplo muestra cómo desplegar un servidor de inferencia para **Meta Llama 3 8B Instruct** en una GPU NVIDIA A100 usando Velar en menos de 60 segundos. **Velar ya está live y puedes empezar hoy mismo.**

## Características de este ejemplo
- **Cero configuración:** Sin Dockerfiles ni archivos YAML.
- **Facturación por segundo:** Solo pagas mientras el modelo está cargado y procesando.
- **Infraestructura Serverless:** Velar provisiona la GPU y construye el contenedor automáticamente.

## Requisitos previos
1. Instalar el SDK de Velar:
   ```bash
   pip install velar
   ```
2. Obtener tu API Key en [velar.run](https://velar.run/dashboard/settings) y configurarla:
   ```bash
   export VELAR_API_KEY="tu_api_key_aqui"
   ```

## Cómo ejecutarlo

Simplemente ejecuta el script de Python:
```bash
python inference.py
```

## ¿Qué está pasando bajo el capó?
1. **Velar** detecta tus dependencias (`transformers`, `torch`, `accelerate`).
2. Crea una imagen optimizada basada en `pytorch/pytorch:2.2.1-cuda12.1`.
3. Provisiona una **GPU A100 80GB** ($2.36/hr) en segundos.
4. Ejecuta la función `generate()` remotamente y te devuelve el resultado por la terminal.

---
¿Quieres probar más modelos? Visita el [Velar Cookbook](https://github.com/velar-run/cookbook) para más ejemplos de Flux, Whisper y Fine-tuning.
