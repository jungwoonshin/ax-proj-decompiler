#!/usr/bin/env python3
"""Test script to verify GPU usage during model loading and training."""

import torch
import time
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

print("="*80)
print("GPU Usage Test")
print("="*80)

print(f"\nCUDA Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU Device: {torch.cuda.get_device_name(0)}")
    print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
    
    # Check initial GPU memory
    torch.cuda.empty_cache()
    initial_memory = torch.cuda.memory_allocated(0) / 1e9
    print(f"Initial GPU Memory Used: {initial_memory:.2f} GB")
    
    # Try loading a small model first to test
    print("\nTesting with a small model first...")
    try:
        model_name = "Qwen/Qwen2.5-Coder-1.5B-Instruct"  # Much smaller for testing
        print(f"Loading {model_name}...")
        
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            trust_remote_code=True,
            torch_dtype=torch.float16,
            device_map="auto",
            load_in_4bit=True,
        )
        
        memory_after_load = torch.cuda.memory_allocated(0) / 1e9
        print(f"GPU Memory After Load: {memory_after_load:.2f} GB")
        print(f"Memory Increase: {memory_after_load - initial_memory:.2f} GB")
        
        # Check model device
        print(f"Model device: {next(model.parameters()).device}")
        
        # Test forward pass
        print("\nTesting forward pass...")
        inputs = tokenizer("Hello", return_tensors="pt")
        inputs = {k: v.to(model.device) for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = model(**inputs)
        
        print("Forward pass successful!")
        print(f"GPU Memory After Forward: {torch.cuda.memory_allocated(0) / 1e9:.2f} GB")
        
        # Check GPU utilization
        print("\nGPU should be utilized now. Check with: nvidia-smi")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
else:
    print("CUDA not available!")
