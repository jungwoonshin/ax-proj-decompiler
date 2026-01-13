I am building a fine-tuning dataset for a "Decompiler LLM" (Qwen2.5-Coder). The goal is to train the model to take **LLVM IR** as input and output optimized **C6000-style C code**.

Please write a Python script named `generate_c6000_dataset.py` to automate the generation of this dataset.

### 1. Script Logic
The script should loop `N` times (default N=100) and perform these steps:

1.  **Generate a C Source File:**
    * Create a file `temp_dsp.c`.
    * Generate a C function implementing a random DSP kernel (e.g., FIR filter, IIR filter, Vector Dot Product, Matrix Multiply, 1D Convolution).
    * **C6000 Style Constraints:**
        * Use the `restrict` keyword heavily for pointer arguments (essential for DSP optimization).
        * Use standard types `short`, `int`, `long long`, `float`.
        * Include a header/macro block at the top to mock TI-specific intrinsics if you use them (e.g., `#define _mpy(a,b) ((a)*(b))`) so that standard Clang can compile it without errors.
        * Add comments explaining the DSP logic (this helps the model learn context).

2.  **Compile to LLVM IR:**
    * Use `subprocess` to invoke Clang.
    * Command: `clang -S -emit-llvm -O2 -fno-discard-value-names -m32 temp_dsp.c -o temp_dsp.ll`
    * *Note:* We use `-O2` to get optimized IR (which is harder and more valuable to decompile) and `-fno-discard-value-names` to keep variable names readable in the IR.

3.  **Process and Clean:**
    * Read `temp_dsp.ll`. Strip out lines starting with `target datalayout`, `target triple`, and `attributes #` to make the IR context-agnostic and shorter.
    * Read `temp_dsp.c`.

4.  **Save to JSONL:**
    * Append a JSON object to `dataset.jsonl` in this format:
        ```json
        {
          "instruction": "Decompile this LLVM IR into C6000-optimized C code.",
          "input": "<CONTENT_OF_LL_FILE>",
          "output": "<CONTENT_OF_C_FILE>"
        }
        ```

### 2. Implementation Details for You
* Use the `random` module to vary the kernel parameters (e.g., vary loop counts, array sizes, or mix `int` vs `short` versions).
* Ensure the script cleans up the temporary `.c` and `.ll` files after each iteration.
* Please provide the full, runnable Python code.

### 3. Immediate Action
After writing the script, please execute a dry run of 1 iteration to verify that `clang` works in this environment and the JSONL file is created correctly.
