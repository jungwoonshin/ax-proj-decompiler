#!/bin/bash
# Full pipeline: Monitor training and run evaluation when complete

set -e

echo "=================================================================================="
echo "Decompiler LLM Fine-tuning and Evaluation Pipeline"
echo "=================================================================================="
echo ""

# Check if training is already running
if pgrep -f "finetune_qwen.py" > /dev/null; then
    echo "✓ Training is already running"
    echo "  Monitor with: tail -f training.log"
    echo "  Check GPU: watch -n 1 nvidia-smi"
    echo ""
    echo "Waiting for training to complete..."
    python3 wait_and_evaluate.py
else
    echo "Training is not running. Starting training..."
    echo ""
    
    # Start training in background
    export PATH="$HOME/.local/bin:$PATH"
    nohup python3 finetune_qwen.py \
        --model_name "Qwen/Qwen3-Coder-30B-A3B-Instruct" \
        --num_epochs 3 \
        --batch_size 1 \
        > training.log 2>&1 &
    
    TRAIN_PID=$!
    echo "Training started (PID: $TRAIN_PID)"
    echo "Monitor with: tail -f training.log"
    echo ""
    
    # Wait for training to complete and run evaluation
    echo "Waiting for training to complete, then running evaluation..."
    python3 wait_and_evaluate.py
fi

echo ""
echo "=================================================================================="
echo "Pipeline Complete!"
echo "=================================================================================="
echo "Training log: training.log"
echo "Evaluation report: evaluation_report.txt"
echo "Fine-tuned model: ./qwen_finetuned/"
