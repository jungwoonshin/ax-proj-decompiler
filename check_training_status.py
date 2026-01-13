#!/usr/bin/env python3
"""Check if training is running and using GPU."""

import subprocess
import sys
import os

def check_gpu_usage():
    """Check current GPU usage."""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total", 
             "--format=csv,noheader,nounits"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            gpu, mem_used, mem_total = result.stdout.strip().split(', ')
            print(f"GPU Utilization: {gpu}%")
            print(f"GPU Memory: {mem_used}MB / {mem_total}MB ({int(mem_used)*100//int(mem_total)}%)")
            return int(gpu), int(mem_used)
    except Exception as e:
        print(f"Error checking GPU: {e}")
    return 0, 0

def check_training_process():
    """Check if training process is running."""
    try:
        result = subprocess.run(
            ["ps", "aux"],
            capture_output=True,
            text=True
        )
        lines = result.stdout.split('\n')
        training_processes = [l for l in lines if 'finetune_qwen' in l or 'python.*qwen' in l]
        
        if training_processes:
            print("\nTraining processes found:")
            for proc in training_processes:
                print(f"  {proc}")
            return True
        else:
            print("\nNo training processes found.")
            return False
    except Exception as e:
        print(f"Error checking processes: {e}")
    return False

def check_model_files():
    """Check if model files exist (indicating download/loading)."""
    cache_dir = os.path.expanduser("~/.cache/huggingface/hub")
    print(f"\nChecking Hugging Face cache: {cache_dir}")
    
    if os.path.exists(cache_dir):
        # Look for Qwen models
        import glob
        qwen_dirs = glob.glob(os.path.join(cache_dir, "**/models--Qwen*"), recursive=True)
        if qwen_dirs:
            print(f"Found {len(qwen_dirs)} Qwen model directories in cache")
            for d in qwen_dirs[:3]:  # Show first 3
                print(f"  {d}")
        else:
            print("No Qwen models found in cache (may still be downloading)")
    else:
        print("Hugging Face cache directory not found")

if __name__ == "__main__":
    print("="*80)
    print("Training Status Check")
    print("="*80)
    
    gpu_util, mem_used = check_gpu_usage()
    has_training = check_training_process()
    check_model_files()
    
    print("\n" + "="*80)
    print("Summary:")
    print(f"  GPU Utilization: {gpu_util}%")
    print(f"  GPU Memory Used: {mem_used}MB")
    print(f"  Training Running: {'Yes' if has_training else 'No'}")
    
    if gpu_util == 0 and not has_training:
        print("\n⚠️  GPU usage is 0% and no training process found.")
        print("   Possible reasons:")
        print("   1. Training hasn't started yet")
        print("   2. Model is still downloading")
        print("   3. Training script failed to start")
        print("\n   To start training, run:")
        print("   python3 finetune_qwen.py")
    elif gpu_util == 0 and has_training:
        print("\n⚠️  Training process found but GPU usage is 0%.")
        print("   This might mean:")
        print("   1. Model is still loading")
        print("   2. Training is in data preparation phase")
        print("   3. There's a device placement issue")
    elif gpu_util > 0:
        print(f"\n✓ GPU is being used ({gpu_util}%)")
