import velar

# 1. Define the application
app = velar.App("llama3-fine-tuning")

# 2. Optimized Image for Fine-Tuning
# Unsloth makes training 2x faster and uses 70% less memory.
image = (
    velar.Image.from_registry("nvidia/cuda:12.1.1-devel-ubuntu22.04")
    .run_commands(
        "apt-get update && apt-get install -y python3-pip python3-dev",
        "ln -s /usr/bin/python3 /usr/bin/python"
    )
    .pip_install(
        "unsloth", "torch", "xformers", "trl", "peft", "accelerate", "bitsandbytes"
    )
)

# 3. Fine-tuning function (Dedicated A100 80GB)
# Serverless Job: You only pay for the exact training duration.
@app.function(gpu="A100", image=image, timeout=7200)
def train_lora(dataset_name: str):
    from unsloth import FastLanguageModel
    import torch
    from trl import SFTTrainer
    from transformers import TrainingArguments
    from datasets import load_dataset

    # Load Model & Tokenizer
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name="unsloth/llama-3-8b-bnb-4bit",
        max_seq_length=2048,
        load_in_4bit=True,
    )

    # Add LoRA adapters
    model = FastLanguageModel.get_peft_model(
        model,
        r=16,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        lora_alpha=16,
        lora_dropout=0,
        bias="none",
    )

    # Load Dataset
    dataset = load_dataset(dataset_name, split="train")

    # Start Trainer
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=2048,
        args=TrainingArguments(
            per_device_train_batch_size=2,
            gradient_accumulation_steps=4,
            warmup_steps=5,
            max_steps=60,
            learning_rate=2e-4,
            fp16=not torch.cuda.is_bf16_supported(),
            bf16=torch.cuda.is_bf16_supported(),
            logging_steps=1,
            output_dir="outputs",
        ),
    )

    trainer.train()
    return "Fine-tuning complete! Model saved to /outputs"

# 4. Local execution
@app.local_entrypoint()
def main():
    print("🚀 Starting Llama 3 Fine-Tuning on Velar...")
    app.deploy()

    print("📡 Launching remote training job on A100...")
    result = train_lora.remote(dataset_name="yahma/alpaca-cleaned")
    print(f"✨ Result: {result}")

if __name__ == "__main__":
    main()
