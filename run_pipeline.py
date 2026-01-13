#!/usr/bin/env python3
"""
Main pipeline script to download model, fine-tune, and evaluate.
"""

import subprocess
import sys
import os
import argparse


def run_command(cmd, description):
    """Run a command and handle errors."""
    print(f"\n{'='*80}")
    print(f"{description}")
    print(f"{'='*80}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"Error: {description} failed with exit code {result.returncode}")
        sys.exit(1)
    return result


def main():
    parser = argparse.ArgumentParser(description="Run full pipeline: download, fine-tune, evaluate")
    parser.add_argument(
        "--model_name",
        type=str,
        default="Qwen/Qwen3-Coder-30B-A3B-Instruct",
        help="Model name to download and fine-tune"
    )
    parser.add_argument(
        "--skip_download",
        action="store_true",
        help="Skip model download (use if already downloaded)"
    )
    parser.add_argument(
        "--skip_finetune",
        action="store_true",
        help="Skip fine-tuning (use if already fine-tuned)"
    )
    parser.add_argument(
        "--num_epochs",
        type=int,
        default=3,
        help="Number of training epochs"
    )
    
    args = parser.parse_args()
    
    # Step 1: Install dependencies
    if not args.skip_download:
        print("Installing required packages...")
        run_command(
            "pip install -q torch transformers peft datasets accelerate bitsandbytes sentencepiece protobuf",
            "Installing dependencies"
        )
    
    # Step 2: Download model (happens automatically when loading)
    if not args.skip_download:
        print(f"\nModel {args.model_name} will be downloaded automatically when loading.")
        print("You can verify the model exists by checking Hugging Face.")
    
    # Step 3: Fine-tune
    if not args.skip_finetune:
        run_command(
            f"python3 finetune_qwen.py --model_name {args.model_name} --num_epochs {args.num_epochs}",
            "Fine-tuning model"
        )
    else:
        print("\nSkipping fine-tuning (using existing model)")
    
    # Step 4: Evaluate
    model_path = "./qwen_finetuned"
    if os.path.exists(model_path):
        run_command(
            f"python3 evaluate_model.py --model_path {model_path} --base_model {args.model_name}",
            "Evaluating model"
        )
    else:
        print(f"\nWarning: Model path {model_path} does not exist.")
        print("Please run fine-tuning first or specify the correct model path.")
    
    print("\n" + "="*80)
    print("Pipeline completed!")
    print("="*80)


if __name__ == "__main__":
    main()
