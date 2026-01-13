# Training Status and GPU Usage

## Why GPU Usage is 0%

GPU usage is currently 0% because:

1. **Model Download Phase**: The Qwen3-Coder-30B-A3B-Instruct model (~60GB) is still being downloaded from Hugging Face. This happens on CPU/disk, not GPU.

2. **Model Loading Phase**: After download, the model needs to be loaded into GPU memory with 4-bit quantization. This can take several minutes.

3. **Training Phase**: Only after the model is loaded will GPU utilization increase during actual training.

## Current Status

- ✅ Training script is running (check with `ps aux | grep finetune_qwen`)
- ⏳ Model is downloading/loading (check `tail -f training.log`)
- ⏳ GPU will be used once model is loaded

## Monitor Progress

### Check Training Log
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

## Expected Timeline

1. **Download**: 5-30 minutes (depending on internet speed)
2. **Loading**: 2-5 minutes (loading 30B model into GPU)
3. **Training**: Will show GPU utilization once training starts

## What to Look For

Once the model is loaded, you should see:
- GPU memory usage increase (e.g., 20-40GB for 4-bit quantized 30B model)
- GPU utilization increase (e.g., 50-100% during training)
- Training loss being logged in `training.log`

## If Training Fails

If you see errors in the log:
1. Check available disk space: `df -h`
2. Check GPU memory: `nvidia-smi`
3. Verify CUDA: `python3 -c "import torch; print(torch.cuda.is_available())"`
