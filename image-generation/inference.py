import velar

# 1. Definimos la aplicación
app = velar.App("flux-image-gen")

# 2. Especificamos la imagen y dependencias pesadas
# Flux.1-dev requiere diffusers, transformers y accelerate.
image = (
    velar.Image.from_registry("pytorch/pytorch:2.4.0-cuda12.4-cudnn9-runtime")
    .pip_install(
        "diffusers", 
        "transformers", 
        "accelerate", 
        "sentencepiece", 
        "protobuf"
    )
)

# 3. Decoramos la función para correr en una A100 (80GB recomendada para Flux)
@app.function(gpu="A100", image=image, timeout=600)
def generate(prompt: str) -> bytes:
    from diffusers import FluxPipeline
    import torch
    import io

    # Cargamos el pipeline (esto corre dentro de la GPU remota)
    pipe = FluxPipeline.from_pretrained(
        "black-forest-labs/FLUX.1-dev", 
        torch_dtype=torch.bfloat16
    ).to("cuda")

    # Generamos la imagen
    image = pipe(
        prompt,
        height=1024,
        width=1024,
        guidance_scale=3.5,
        num_inference_steps=50,
        max_sequence_length=512,
        generator=torch.Generator("cpu").manual_seed(0)
    ).images[0]
    
    # Retornamos los bytes de la imagen
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='PNG')
    return img_byte_arr.getvalue()

# 4. Punto de entrada local para probar y guardar el resultado
@app.local_entrypoint()
def main():
    print("🚀 Desplegando generador de imágenes con Flux.1-dev en Velar...")
    
    # Desplegar la aplicación
    app.deploy()

    # Ejecutar la función remotamente
    prompt = "A high-tech cyberpunk city at night with neon signs in neon pink and cyan, cinematic lighting, 8k resolution"
    print(f"🎨 Generando imagen para: '{prompt}'")
    
    image_bytes = generate.remote(prompt)
    
    # Guardamos el resultado localmente
    output_path = "output_flux.png"
    with open(output_path, "wb") as f:
        f.write(image_bytes)
    
    print(f"
✨ Imagen generada con éxito y guardada en: {output_path}")

if __name__ == "__main__":
    main()
