#!/usr/bin/env python3
"""
Wait for training to complete, then run evaluation.
"""

import subprocess
import time
import os
import sys

def check_training_complete():
    """Check if training has completed."""
    log_file = "training.log"
    if not os.path.exists(log_file):
        return False
    
    with open(log_file, 'r') as f:
        content = f.read()
        
    # Check for completion indicators
    if "Fine-tuning completed!" in content:
        return True
    if "Saving fine-tuned model" in content and "Fine-tuning completed!" in content:
        return True
    
    # Check if process is still running
    result = subprocess.run(
        ["ps", "aux"],
        capture_output=True,
        text=True
    )
    has_training = "finetune_qwen" in result.stdout
    
    return not has_training and "Saving fine-tuned model" in content

def check_model_exists():
    """Check if fine-tuned model exists."""
    model_dir = "./qwen_finetuned"
    return os.path.exists(model_dir) and os.path.exists(os.path.join(model_dir, "adapter_config.json"))

def main():
    print("="*80)
    print("Waiting for training to complete...")
    print("="*80)
    
    check_interval = 30  # Check every 30 seconds
    max_wait = 3600 * 2  # Max 2 hours
    
    start_time = time.time()
    last_log_size = 0
    
    while time.time() - start_time < max_wait:
        if check_training_complete() or check_model_exists():
            print("\n✓ Training completed!")
            break
        
        # Show progress
        if os.path.exists("training.log"):
            with open("training.log", 'r') as f:
                f.seek(0, 2)  # Seek to end
                current_size = f.tell()
                if current_size != last_log_size:
                    # Show last few lines
                    f.seek(max(0, current_size - 500))
                    lines = f.readlines()
                    if lines:
                        print(f"\n[{time.strftime('%H:%M:%S')}] Latest training output:")
                        for line in lines[-3:]:
                            print(f"  {line.strip()}")
                    last_log_size = current_size
        
        elapsed = int(time.time() - start_time)
        print(f"\rWaiting... ({elapsed}s elapsed, checking every {check_interval}s)", end="", flush=True)
        time.sleep(check_interval)
    
    if time.time() - start_time >= max_wait:
        print("\n\n⚠️  Timeout waiting for training. Proceeding with evaluation anyway...")
    
    # Run evaluation
    print("\n" + "="*80)
    print("Starting evaluation...")
    print("="*80)
    
    model_path = "./qwen_finetuned"
    base_model = "Qwen/Qwen3-Coder-30B-A3B-Instruct"
    
    if not os.path.exists(model_path):
        print(f"Error: Model path {model_path} does not exist!")
        sys.exit(1)
    
    cmd = [
        "python3", "evaluate_model.py",
        "--model_path", model_path,
        "--base_model", base_model,
        "--test_file", "test.jsonl",
        "--output_file", "evaluation_report.txt"
    ]
    
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd)
    
    if result.returncode == 0:
        print("\n✓ Evaluation completed!")
        print("Report saved to: evaluation_report.txt")
    else:
        print("\n✗ Evaluation failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
