#!/bin/bash
# Monitor GPU usage during training

echo "Monitoring GPU usage. Press Ctrl+C to stop."
echo ""

while true; do
    clear
    echo "=== GPU Status ==="
    nvidia-smi --query-gpu=name,utilization.gpu,utilization.memory,memory.used,memory.total,temperature.gpu --format=csv
    echo ""
    echo "=== Running Python Processes ==="
    ps aux | grep -E "python.*finetune|python.*qwen" | grep -v grep
    echo ""
    echo "Press Ctrl+C to stop monitoring"
    sleep 2
done
