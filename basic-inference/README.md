# Llama 3 Inference on Velar 🚀

This example shows how to deploy an inference server for **Meta Llama 3 8B Instruct** on an NVIDIA A100 GPU using Velar in under 60 seconds.

## Features
- **Zero Config:** No Dockerfiles or YAML required.
- **Per-second Billing:** Only pay while the model is loaded and processing.
- **Serverless Infrastructure:** Velar provisions the GPU and builds the container automatically.

## How to run

```bash
python inference.py
```

## Cost Analysis
- **A100 Price on Velar:** $2.36/hr.
- **Modal Reference:** $2.50/hr (**6% more expensive**).
