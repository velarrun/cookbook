import velar

# 1. Definimos la aplicación
app = velar.App("llama3-inference")

# 2. Especificamos la imagen y dependencias
# Velar construirá el contenedor automáticamente por ti.
image = (
    velar.Image.from_registry("pytorch/pytorch:2.2.1-cuda12.1-cudnn8-runtime")
    .pip_install("transformers", "accelerate", "torch")
)

# 3. Decoramos la función para que corra en una GPU remota
@app.function(gpu="A100", image=image, timeout=3600)
def generate(prompt: str) -> str:
    from transformers import pipeline
    import torch

    # Cargamos el pipeline (esto corre dentro de la GPU remota)
    pipe = pipeline(
        "text-generation",
        model="meta-llama/Meta-Llama-3-8B-Instruct",
        device_map="auto",
        torch_dtype=torch.bfloat16
    )

    outputs = pipe(
        prompt,
        max_new_tokens=512,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.95
    )
    
    return outputs[0]["generated_text"]

# 4. Punto de entrada local para probar
@app.local_entrypoint()
def main():
    print("🚀 Desplegando función en Velar...")
    
    # Desplegar la aplicación (construye imagen + provisiona GPU)
    app.deploy()

    # Ejecutar la función remotamente en la GPU A100
    prompt = "Explica qué es el Deep Learning en 3 frases simples."
    print(f"📡 Enviando prompt: {prompt}")
    
    result = generate.remote(prompt)
    print(f"
✨ Resultado de Llama 3:
{result}")

if __name__ == "__main__":
    main()
