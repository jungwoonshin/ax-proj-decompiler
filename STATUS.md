# Training and Evaluation Status

## Current Status

✅ **Model Downloaded**: Qwen3-Coder-30B-A3B-Instruct  
✅ **Training Started**: Fine-tuning on `train.jsonl` (70 examples)  
⏳ **Training In Progress**: 0/54 steps (3 epochs)  
⏳ **Evaluation Pending**: Will run on `test.jsonl` (30 examples) after training

## Training Details

- **Model**: Qwen3-Coder-30B-A3B-Instruct (4-bit quantized)
- **Method**: LoRA fine-tuning (843M trainable params, 2.69% of total)
- **Dataset**: 70 training examples from train.jsonl
- **Epochs**: 3
- **Batch Size**: 1 (with gradient accumulation: 4)
- **GPU**: NVIDIA A100 80GB
- **Expected Steps**: 54 total (18 steps/epoch × 3 epochs)

## Monitoring

### Check Training Progress
```bash
tail -f training.log
```

### Check GPU Usage
```bash
watch -n 1 nvidia-smi
```

### Check Training Status
```bash
python3 check_training_status.py
```

### Monitor Continuously
```bash
./monitor_gpu.sh
```

## Automatic Evaluation

Once training completes, evaluation will automatically run on `test.jsonl`.

### Manual Evaluation (if needed)
```bash
python3 evaluate_model.py \
    --model_path ./qwen_finetuned \
    --base_model Qwen/Qwen3-Coder-30B-A3B-Instruct \
    --test_file test.jsonl \
    --output_file evaluation_report.txt
```

## Expected Timeline

- **Model Loading**: ~1 minute ✅ (completed)
- **Training**: ~30-60 minutes (depending on GPU)
- **Evaluation**: ~5-10 minutes (30 test examples)

## Files

- `training.log` - Training progress and logs
- `evaluation_report.txt` - Evaluation results (generated after training)
- `./qwen_finetuned/` - Fine-tuned model directory
- `train.jsonl` - Training dataset (70 examples)
- `test.jsonl` - Test dataset (30 examples)

## Next Steps

1. Wait for training to complete (monitor with `tail -f training.log`)
2. Evaluation will run automatically via `wait_and_evaluate.py`
3. Check `evaluation_report.txt` for results
