#!/usr/bin/env python3
"""
Fine-tune Qwen3-Coder-30B-A3B model on the decompiler dataset.
Uses LoRA for efficient fine-tuning.
"""

import json
import os
import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
    BitsAndBytesConfig
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from datasets import Dataset
import argparse


def load_dataset_from_jsonl(file_path):
    """Load dataset from JSONL file."""
    data = []
    with open(file_path, 'r') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def format_prompt(example):
    """Format the prompt for instruction tuning."""
    instruction = example.get('instruction', 'Decompile this LLVM IR into C6000-optimized C code.')
    input_text = example.get('input', '')
    output_text = example.get('output', '')
    
    # Format as Qwen chat format
    prompt = f"<|im_start|>system\nYou are a helpful assistant that decompiles LLVM IR to C6000-optimized C code.<|im_end|>\n<|im_start|>user\n{instruction}\n\n{input_text}<|im_end|>\n<|im_start|>assistant\n{output_text}<|im_end|>"
    
    return {"text": prompt}


def tokenize_function(examples, tokenizer, max_length=2048):
    """Tokenize the examples."""
    tokenized = tokenizer(
        examples["text"],
        truncation=True,
        max_length=max_length,
        padding=False,
        return_tensors=None
    )
    tokenized["labels"] = tokenized["input_ids"].copy()
    return tokenized


def main():
    parser = argparse.ArgumentParser(description="Fine-tune Qwen3-Coder model")
    parser.add_argument(
        "--model_name",
        type=str,
        default="Qwen/Qwen3-Coder-30B-A3B-Instruct",
        help="Model name or path"
    )
    parser.add_argument(
        "--train_file",
        type=str,
        default="train.jsonl",
        help="Training dataset file"
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default="./qwen_finetuned",
        help="Output directory for fine-tuned model"
    )
    parser.add_argument(
        "--num_epochs",
        type=int,
        default=3,
        help="Number of training epochs"
    )
    parser.add_argument(
        "--batch_size",
        type=int,
        default=1,
        help="Training batch size"
    )
    parser.add_argument(
        "--learning_rate",
        type=float,
        default=2e-4,
        help="Learning rate"
    )
    parser.add_argument(
        "--lora_r",
        type=int,
        default=16,
        help="LoRA rank"
    )
    parser.add_argument(
        "--lora_alpha",
        type=int,
        default=32,
        help="LoRA alpha"
    )
    
    args = parser.parse_args()
    
    print(f"Loading model: {args.model_name}")
    print("This may take a while for the first time (downloading model)...")
    
    # Load tokenizer
    tokenizer = AutoTokenizer.from_pretrained(
        args.model_name,
        trust_remote_code=True
    )
    
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    
    # Load model with 4-bit quantization for memory efficiency
    print("Loading model with 4-bit quantization...")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA device: {torch.cuda.get_device_name(0)}")
        print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
        initial_memory = torch.cuda.memory_allocated(0) / 1e9
        print(f"Initial GPU Memory Used: {initial_memory:.2f} GB")
    
    # Configure 4-bit quantization
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=True,
    )
    
    print(f"Downloading/loading model: {args.model_name}")
    print("This may take a while for the first time...")
    
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name,
        trust_remote_code=True,
        quantization_config=bnb_config,
        device_map="auto",
    )
    
    # Verify model is on GPU
    if torch.cuda.is_available():
        model_device = next(model.parameters()).device
        print(f"Model device: {model_device}")
        memory_after_load = torch.cuda.memory_allocated(0) / 1e9
        print(f"GPU Memory After Load: {memory_after_load:.2f} GB")
        print(f"Memory Increase: {memory_after_load - initial_memory:.2f} GB")
    
    # Prepare model for LoRA training
    model = prepare_model_for_kbit_training(model)
    
    # Configure LoRA
    lora_config = LoraConfig(
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM"
    )
    
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()
    
    # Load and prepare dataset
    print(f"Loading training dataset from {args.train_file}...")
    train_data = load_dataset_from_jsonl(args.train_file)
    print(f"Loaded {len(train_data)} training examples")
    
    # Format prompts
    formatted_data = [format_prompt(ex) for ex in train_data]
    dataset = Dataset.from_list(formatted_data)
    
    # Tokenize
    print("Tokenizing dataset...")
    def tokenize_batch(examples):
        return tokenize_function(examples, tokenizer)
    
    tokenized_dataset = dataset.map(
        tokenize_batch,
        batched=True,
        remove_columns=dataset.column_names
    )
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=args.output_dir,
        num_train_epochs=args.num_epochs,
        per_device_train_batch_size=args.batch_size,
        gradient_accumulation_steps=4,
        learning_rate=args.learning_rate,
        fp16=True,
        logging_steps=10,
        save_steps=100,
        save_total_limit=3,
        warmup_steps=50,
        report_to="none",
        remove_unused_columns=False,
        dataloader_pin_memory=True,
        dataloader_num_workers=0,
    )
    
    # Data collator
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )
    
    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset,
        data_collator=data_collator,
    )
    
    # Train
    print("Starting training...")
    print(f"Model is on device: {next(model.parameters()).device}")
    print(f"Training will use GPU: {torch.cuda.is_available()}")
    
    # Verify data will be on GPU
    sample = tokenized_dataset[0]
    print(f"Sample keys: {sample.keys()}")
    
    trainer.train()
    
    # Save model
    print(f"Saving fine-tuned model to {args.output_dir}...")
    trainer.save_model()
    tokenizer.save_pretrained(args.output_dir)
    
    print("Fine-tuning completed!")


if __name__ == "__main__":
    main()
