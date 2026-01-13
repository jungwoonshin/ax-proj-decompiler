#!/usr/bin/env python3
"""
Generate a fine-tuning dataset for Decompiler LLM.
Takes LLVM IR as input and outputs C6000-optimized C code.
"""

import random
import subprocess
import json
import os
import sys
from pathlib import Path


# Mock TI intrinsics header
TI_INTRINSICS_HEADER = """
// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))
"""


def generate_fir_filter(tap_count=None):
    """Generate a Finite Impulse Response (FIR) filter kernel."""
    if tap_count is None:
        tap_count = random.choice([4, 8, 16, 32])
    
    c_code = f"""// FIR Filter: {tap_count}-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to {tap_count-1}
void fir_filter(const short *restrict x, const short *restrict h, 
                short *restrict y, int n_samples) {{
    int i, j;
    long long acc;
    
    for (i = 0; i < n_samples; i++) {{
        acc = 0;
        for (j = 0; j < {tap_count}; j++) {{
            if (i >= j) {{
                acc += (long long)h[j] * (long long)x[i - j];
            }}
        }}
        y[i] = (short)(acc >> 15);  // Scale down
    }}
}}
"""
    return c_code


def generate_iir_filter(order=None):
    """Generate an Infinite Impulse Response (IIR) filter kernel."""
    if order is None:
        order = random.choice([2, 4, 6])
    
    c_code = f"""// IIR Filter: {order}-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_samples) {{
    int i, j;
    long long acc;
    short a[{order}], b[{order}];
    
    // Initialize filter coefficients (example values)
    for (j = 0; j < {order}; j++) {{
        a[j] = (short)(32767 / ({order} + 1));
        b[j] = (short)(32767 / ({order} + 1));
    }}
    
    for (i = 0; i < n_samples; i++) {{
        acc = (long long)x[i] * (long long)b[0];
        for (j = 1; j < {order} && i >= j; j++) {{
            acc += (long long)x[i - j] * (long long)b[j];
            acc -= (long long)y[i - j] * (long long)a[j];
        }}
        y[i] = (short)(acc >> 15);
    }}
}}
"""
    return c_code


def generate_vector_dot_product(vec_size=None):
    """Generate a vector dot product kernel."""
    if vec_size is None:
        vec_size = random.choice([16, 32, 64, 128])
    
    use_short = random.choice([True, False])
    type_str = "short" if use_short else "int"
    acc_type = "int" if use_short else "long long"
    
    c_code = f"""// Vector Dot Product: {vec_size} elements
// Computes sum(a[i] * b[i]) for i=0 to {vec_size-1}
{acc_type} vector_dot_product(const {type_str} *restrict a, 
                              const {type_str} *restrict b) {{
    int i;
    {acc_type} sum = 0;
    
    for (i = 0; i < {vec_size}; i++) {{
        sum += ({acc_type})a[i] * ({acc_type})b[i];
    }}
    
    return sum;
}}
"""
    return c_code


def generate_matrix_multiply(rows=None, cols=None, inner=None):
    """Generate a matrix multiplication kernel."""
    if rows is None:
        rows = random.choice([4, 8, 16])
    if cols is None:
        cols = random.choice([4, 8, 16])
    if inner is None:
        inner = random.choice([4, 8, 16])
    
    use_short = random.choice([True, False])
    type_str = "short" if use_short else "int"
    acc_type = "int" if use_short else "long long"
    
    c_code = f"""// Matrix Multiply: A[{rows}][{inner}] * B[{inner}][{cols}] = C[{rows}][{cols}]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to {inner-1}
void matrix_multiply(const {type_str} *restrict A, const {type_str} *restrict B,
                     {type_str} *restrict C) {{
    int i, j, k;
    {acc_type} acc;
    
    for (i = 0; i < {rows}; i++) {{
        for (j = 0; j < {cols}; j++) {{
            acc = 0;
            for (k = 0; k < {inner}; k++) {{
                acc += ({acc_type})A[i * {inner} + k] * ({acc_type})B[k * {cols} + j];
            }}
            C[i * {cols} + j] = ({type_str})(acc >> 15);
        }}
    }}
}}
"""
    return c_code


def generate_conv1d(kernel_size=None):
    """Generate a 1D convolution kernel."""
    if kernel_size is None:
        kernel_size = random.choice([3, 5, 7, 9])
    
    input_size = random.choice([32, 64, 128])
    
    c_code = f"""// 1D Convolution: kernel size {kernel_size}, input size {input_size}
// y[i] = sum(k[j] * x[i+j]) for j=0 to {kernel_size-1}
void conv1d(const short *restrict x, const short *restrict k,
            short *restrict y) {{
    int i, j;
    long long acc;
    int pad = {kernel_size} / 2;
    
    for (i = 0; i < {input_size}; i++) {{
        acc = 0;
        for (j = 0; j < {kernel_size}; j++) {{
            int idx = i + j - pad;
            if (idx >= 0 && idx < {input_size}) {{
                acc += (long long)k[j] * (long long)x[idx];
            }}
        }}
        y[i] = (short)(acc >> 15);
    }}
}}
"""
    return c_code


def generate_random_kernel():
    """Generate a random DSP kernel."""
    kernel_type = random.choice([
        'fir', 'iir', 'dot_product', 'matrix_mult', 'conv1d'
    ])
    
    if kernel_type == 'fir':
        return generate_fir_filter()
    elif kernel_type == 'iir':
        return generate_iir_filter()
    elif kernel_type == 'dot_product':
        return generate_vector_dot_product()
    elif kernel_type == 'matrix_mult':
        return generate_matrix_multiply()
    elif kernel_type == 'conv1d':
        return generate_conv1d()
    else:
        return generate_fir_filter()  # fallback


def clean_llvm_ir(ir_content):
    """Remove target-specific lines from LLVM IR."""
    lines = ir_content.split('\n')
    cleaned_lines = []
    
    for line in lines:
        # Skip target datalayout, target triple, and attributes
        if line.strip().startswith('target datalayout'):
            continue
        if line.strip().startswith('target triple'):
            continue
        if line.strip().startswith('attributes #'):
            continue
        if line.strip() == 'attributes #0 = { ... }':
            continue
        cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)


def compile_to_llvm_ir(c_file, ll_file):
    """Compile C file to LLVM IR using Clang."""
    cmd = [
        'clang', '-S', '-emit-llvm', '-O2',
        '-fno-discard-value-names', '-m32',
        c_file, '-o', ll_file
    ]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error compiling {c_file}: {e.stderr}", file=sys.stderr)
        return False
    except FileNotFoundError:
        print("Error: clang not found. Please install Clang.", file=sys.stderr)
        return False


def generate_dataset_entry(c_code, ll_content):
    """Create a dataset entry in JSON format."""
    return {
        "instruction": "Decompile this LLVM IR into C6000-optimized C code.",
        "input": ll_content,
        "output": c_code
    }


def main(n_iterations=100):
    """Main function to generate the dataset."""
    temp_c_file = "temp_dsp.c"
    temp_ll_file = "temp_dsp.ll"
    output_file = "dataset.jsonl"
    
    print(f"Generating {n_iterations} dataset entries...")
    print(f"Output file: {output_file}")
    
    successful = 0
    failed = 0
    
    # Open output file in append mode
    with open(output_file, 'w') as fout:
        for i in range(n_iterations):
            if (i + 1) % 10 == 0:
                print(f"Progress: {i + 1}/{n_iterations} (successful: {successful}, failed: {failed})")
            
            try:
                # Generate C code
                c_code = TI_INTRINSICS_HEADER + "\n" + generate_random_kernel()
                
                # Write temporary C file
                with open(temp_c_file, 'w') as f:
                    f.write(c_code)
                
                # Compile to LLVM IR
                if not compile_to_llvm_ir(temp_c_file, temp_ll_file):
                    failed += 1
                    continue
                
                # Read and clean LLVM IR
                with open(temp_ll_file, 'r') as f:
                    ll_content = f.read()
                
                cleaned_ir = clean_llvm_ir(ll_content)
                
                # Create dataset entry
                entry = generate_dataset_entry(c_code, cleaned_ir)
                
                # Write to JSONL
                fout.write(json.dumps(entry) + '\n')
                fout.flush()
                
                successful += 1
                
            except Exception as e:
                print(f"Error in iteration {i + 1}: {e}", file=sys.stderr)
                failed += 1
            finally:
                # Clean up temporary files
                for temp_file in [temp_c_file, temp_ll_file]:
                    if os.path.exists(temp_file):
                        os.remove(temp_file)
    
    print(f"\nCompleted!")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Dataset saved to: {output_file}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Generate fine-tuning dataset for Decompiler LLM"
    )
    parser.add_argument(
        '-n', '--iterations',
        type=int,
        default=100,
        help='Number of iterations (default: 100)'
    )
    
    args = parser.parse_args()
    main(args.iterations)
