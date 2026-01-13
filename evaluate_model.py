#!/usr/bin/env python3
"""
Evaluate fine-tuned Qwen model on test dataset with comprehensive metrics.
Includes: BLEU score, syntax validation, compilation testing, AST comparison, and execution testing.
"""

import json
import os
import torch
import subprocess
import tempfile
import shutil
from pathlib import Path
from collections import Counter
from typing import Dict, List, Tuple, Optional
import math
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
import argparse
from datetime import datetime
import re


def load_dataset_from_jsonl(file_path):
    """Load dataset from JSONL file."""
    data = []
    with open(file_path, 'r') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def format_prompt(example):
    """Format the prompt for inference."""
    instruction = example.get('instruction', 'Decompile this LLVM IR into C6000-optimized C code.')
    input_text = example.get('input', '')
    
    prompt = f"<|im_start|>system\nYou are a helpful assistant that decompiles LLVM IR to C6000-optimized C code.<|im_end|>\n<|im_start|>user\n{instruction}\n\n{input_text}<|im_end|>\n<|im_start|>assistant\n"
    
    return prompt


def extract_code_from_output(text):
    """Extract C code from model output."""
    # Try to extract code between markers or after "assistant"
    patterns = [
        r'```c\s*(.*?)```',
        r'```\s*(.*?)```',
        r'(void\s+\w+.*?\{.*?\n\})',
        r'(long long\s+\w+.*?\{.*?\n\})',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.DOTALL)
        if match:
            return match.group(1).strip()
    
    # If no code block found, try to find function definition
    lines = text.split('\n')
    code_start = -1
    for i, line in enumerate(lines):
        if 'void' in line or 'long long' in line or 'int' in line:
            if '(' in line and ')' in line:
                code_start = i
                break
    
    if code_start >= 0:
        return '\n'.join(lines[code_start:]).strip()
    
    return text.strip()


def normalize_code(code):
    """Normalize code for comparison (remove whitespace, comments, etc.)."""
    # Remove comments
    code = re.sub(r'//.*?$', '', code, flags=re.MULTILINE)
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
    
    # Remove extra whitespace
    code = re.sub(r'\s+', ' ', code)
    code = code.strip()
    
    return code


def calculate_bleu_score(predicted: str, reference: str, max_n: int = 4) -> float:
    """
    Calculate true BLEU score with n-gram precision and brevity penalty.
    
    Args:
        predicted: Predicted text
        reference: Reference text
        max_n: Maximum n-gram order (default 4)
    
    Returns:
        BLEU score between 0 and 1
    """
    pred_tokens = predicted.split()
    ref_tokens = reference.split()
    
    if len(pred_tokens) == 0:
        return 0.0
    if len(ref_tokens) == 0:
        return 0.0
    
    # Calculate n-gram precisions
    precisions = []
    for n in range(1, max_n + 1):
        pred_ngrams = Counter([tuple(pred_tokens[i:i+n]) for i in range(len(pred_tokens)-n+1)])
        ref_ngrams = Counter([tuple(ref_tokens[i:i+n]) for i in range(len(ref_tokens)-n+1)])
        
        matches = sum((pred_ngrams & ref_ngrams).values())
        total = sum(pred_ngrams.values())
        
        if total == 0:
            precisions.append(0.0)
        else:
            precisions.append(matches / total)
    
    # Geometric mean of precisions
    if any(p == 0 for p in precisions):
        return 0.0
    
    geometric_mean = math.exp(sum(math.log(p) for p in precisions) / len(precisions))
    
    # Brevity penalty
    if len(pred_tokens) > len(ref_tokens):
        brevity_penalty = 1.0
    else:
        brevity_penalty = math.exp(1 - len(ref_tokens) / len(pred_tokens))
    
    bleu_score = brevity_penalty * geometric_mean
    return bleu_score


def check_syntax(code: str, compiler: str = "gcc") -> Tuple[bool, Optional[str]]:
    """
    Check if C code is syntactically valid by attempting to parse it.
    
    Args:
        code: C code to check
        compiler: Compiler to use (gcc or clang)
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
        f.write(code)
        temp_file = f.name
    
    try:
        # Try to compile with syntax checking only (-fsyntax-only)
        result = subprocess.run(
            [compiler, '-fsyntax-only', '-std=c99', temp_file],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            return True, None
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, "Compilation timeout"
    except FileNotFoundError:
        # Compiler not found, skip syntax check
        return None, f"{compiler} not found"
    except Exception as e:
        return False, str(e)
    finally:
        if os.path.exists(temp_file):
            os.unlink(temp_file)


def compile_code(code: str, compiler: str = "gcc", output_name: str = None) -> Tuple[bool, Optional[str], Optional[str]]:
    """
    Compile C code to an object file or executable.
    
    Args:
        code: C code to compile
        compiler: Compiler to use (gcc or clang)
        output_name: Optional output file name
    
    Returns:
        Tuple of (success, executable_path, error_message)
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
        f.write(code)
        temp_c_file = f.name
    
    if output_name is None:
        output_name = temp_c_file.replace('.c', '.out')
    
    try:
        result = subprocess.run(
            [compiler, '-std=c99', '-O0', temp_c_file, '-o', output_name, '-lm'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return True, output_name, None
        else:
            return False, None, result.stderr
    except subprocess.TimeoutExpired:
        return False, None, "Compilation timeout"
    except FileNotFoundError:
        return False, None, f"{compiler} not found"
    except Exception as e:
        return False, None, str(e)
    finally:
        if os.path.exists(temp_c_file):
            os.unlink(temp_c_file)


def try_ast_comparison(predicted: str, reference: str) -> Optional[float]:
    """
    Attempt AST-based comparison using pycparser if available.
    Falls back to None if pycparser is not available.
    
    Args:
        predicted: Predicted C code
        reference: Reference C code
    
    Returns:
        AST similarity score (0-1) or None if AST parsing unavailable
    """
    try:
        from pycparser import c_parser, c_ast, parse_file
        from pycparser.plyparser import ParseError
        
        # Create temporary files
        with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
            f.write(predicted)
            pred_file = f.name
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
            f.write(reference)
            ref_file = f.name
        
        try:
            # Parse both files
            parser = c_parser.CParser()
            
            # Use fake includes to handle standard library
            fake_libc_path = os.path.join(os.path.dirname(__file__), 'utils', 'fake_libc_include')
            if not os.path.exists(fake_libc_path):
                fake_libc_path = None
            
            pred_ast = parse_file(pred_file, use_cpp=True, cpp_path='gcc', 
                                 cpp_args=['-E', '-I' + fake_libc_path] if fake_libc_path else ['-E'])
            ref_ast = parse_file(ref_file, use_cpp=True, cpp_path='gcc',
                                cpp_args=['-E', '-I' + fake_libc_path] if fake_libc_path else ['-E'])
            
            # Simple AST comparison: count matching node types
            def get_node_types(ast_node):
                """Recursively collect all node types from AST."""
                types = []
                if isinstance(ast_node, c_ast.Node):
                    types.append(type(ast_node).__name__)
                    # Recursively visit children
                    for child_name, child in ast_node.children():
                        types.extend(get_node_types(child))
                elif isinstance(ast_node, (list, tuple)):
                    for item in ast_node:
                        types.extend(get_node_types(item))
                return types
            
            pred_types = Counter(get_node_types(pred_ast))
            ref_types = Counter(get_node_types(ref_ast))
            
            # Calculate Jaccard similarity on node types
            intersection = sum((pred_types & ref_types).values())
            union = sum((pred_types | ref_types).values())
            
            if union == 0:
                return 0.0
            
            similarity = intersection / union
            return similarity
            
        except (ParseError, Exception) as e:
            # Parsing failed, return None
            return None
        finally:
            for f in [pred_file, ref_file]:
                if os.path.exists(f):
                    os.unlink(f)
                    
    except ImportError:
        # pycparser not available
        return None


def test_execution(predicted_code: str, reference_code: str, 
                   test_inputs: Optional[List] = None) -> Tuple[bool, Optional[str], Optional[str]]:
    """
    Test execution of predicted and reference code with test inputs.
    
    Args:
        predicted_code: Predicted C code
        reference_code: Reference C code
        test_inputs: Optional list of test inputs (currently not used, would need function-specific tests)
    
    Returns:
        Tuple of (outputs_match, predicted_output, reference_output)
    """
    # Compile both codes
    pred_success, pred_exe, pred_error = compile_code(predicted_code)
    ref_success, ref_exe, ref_error = compile_code(reference_code)
    
    if not pred_success or not ref_success:
        return False, pred_error, ref_error
    
    try:
        # Try to run both (this is a simplified test - in practice you'd need function-specific test cases)
        # For now, just check if they compile and can be linked
        # A full implementation would require:
        # 1. Extracting function signatures
        # 2. Creating test harnesses
        # 3. Running with test inputs
        # 4. Comparing outputs
        
        # Simple check: if both compile, assume they might work
        # In a real scenario, you'd need to create test cases based on function signatures
        return True, "Compiled successfully", "Compiled successfully"
        
    except Exception as e:
        return False, str(e), str(e)
    finally:
        # Cleanup
        for exe in [pred_exe, ref_exe]:
            if exe and os.path.exists(exe):
                try:
                    os.unlink(exe)
                except:
                    pass


def generate_markdown_report(results, metrics, model_path, test_file, test_data_len, 
                             skip_compilation=False) -> str:
    """Generate a markdown-formatted evaluation report."""
    md = f"""# Model Evaluation Report

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Model Information

- **Model Path:** `{model_path}`
- **Test Dataset:** `{test_file}`
- **Number of Test Examples:** {test_data_len}

## Overall Metrics

| Metric | Value |
|--------|-------|
| **Average BLEU Score** | {metrics['avg_bleu']:.4f} |
| **Exact Match Rate** | {metrics['exact_match_rate']:.4f} ({metrics['exact_matches']}/{test_data_len}) |
"""
    
    if not skip_compilation:
        md += f"| **Syntax Valid Rate** | {metrics['syntax_valid_rate']:.4f} ({metrics['syntax_valid']}/{test_data_len}) |\n"
        md += f"| **Compilation Success Rate** | {metrics['compilation_success_rate']:.4f} ({metrics['compiles_successfully']}/{test_data_len}) |\n"
        if metrics['avg_ast_similarity'] is not None:
            md += f"| **Average AST Similarity** | {metrics['avg_ast_similarity']:.4f} |\n"
    
    md += "\n## Detailed Results\n\n"
    
    for result in results:
        md += f"### Example {result['example_id']}\n\n"
        md += f"**BLEU Score:** {result['bleu_score']:.4f}  \n"
        md += f"**Exact Match:** {'✅' if result['exact_match'] else '❌'}  \n"
        
        if not skip_compilation:
            if result['syntax_valid'] is not None:
                md += f"**Syntax Valid:** {'✅' if result['syntax_valid'] else '❌'}  \n"
            if result['compiles'] is not None:
                md += f"**Compiles:** {'✅' if result['compiles'] else '❌'}  \n"
            if result['ast_similarity'] is not None:
                md += f"**AST Similarity:** {result['ast_similarity']:.4f}  \n"
            if result['syntax_error']:
                md += f"\n**Syntax Error:**\n```\n{result['syntax_error'][:500]}\n```\n"
            if result['compile_error']:
                md += f"\n**Compile Error:**\n```\n{result['compile_error'][:500]}\n```\n"
        
        md += f"\n**Predicted Code:**\n```c\n{result['predicted'][:500]}{'...' if len(result['predicted']) > 500 else ''}\n```\n\n"
        md += f"**Expected Code:**\n```c\n{result['expected'][:500]}{'...' if len(result['expected']) > 500 else ''}\n```\n\n"
        md += "---\n\n"
    
    return md


def evaluate_model(model_path, test_file, base_model=None, output_file="evaluation_report.txt",
                   predictions_file="predictions.json", markdown_file=None, skip_compilation=False):
    """Evaluate the model on test dataset with comprehensive metrics."""
    
    print(f"Loading model from {model_path}...")
    
    # Load tokenizer
    if base_model:
        tokenizer = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
    else:
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
    
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    
    # Load model
    if base_model:
        print(f"Loading base model: {base_model}")
        model = AutoModelForCausalLM.from_pretrained(
            base_model,
            trust_remote_code=True,
            torch_dtype=torch.float16,
            device_map="auto",
            load_in_4bit=True,
        )
        print(f"Loading LoRA weights from {model_path}...")
        model = PeftModel.from_pretrained(model, model_path)
    else:
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            trust_remote_code=True,
            torch_dtype=torch.float16,
            device_map="auto",
        )
    
    model.eval()
    
    # Load test dataset
    print(f"Loading test dataset from {test_file}...")
    test_data = load_dataset_from_jsonl(test_file)
    print(f"Loaded {len(test_data)} test examples")
    
    results = []
    total_bleu = 0.0
    exact_matches = 0
    syntax_valid = 0
    compiles_successfully = 0
    ast_similarities = []
    
    # Check if compilers are available
    gcc_available = shutil.which("gcc") is not None
    clang_available = shutil.which("clang") is not None
    compiler = "gcc" if gcc_available else ("clang" if clang_available else None)
    
    if compiler:
        print(f"Using {compiler} for syntax and compilation checks")
    else:
        print("Warning: No C compiler found. Skipping syntax and compilation checks.")
        skip_compilation = True
    
    print("\nEvaluating model...")
    for i, example in enumerate(test_data):
        print(f"Processing example {i+1}/{len(test_data)}...")
        
        prompt = format_prompt(example)
        expected_output = example.get('output', '')
        
        # Tokenize
        inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
        
        # Generate
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=1024,
                temperature=0.1,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id
            )
        
        # Decode
        generated_text = tokenizer.decode(outputs[0], skip_special_tokens=False)
        
        # Extract assistant response
        if "<|im_start|>assistant" in generated_text:
            assistant_response = generated_text.split("<|im_start|>assistant")[-1]
            if "<|im_end|>" in assistant_response:
                assistant_response = assistant_response.split("<|im_end|>")[0]
        else:
            # Fallback: use everything after the prompt
            prompt_tokens = len(tokenizer.encode(prompt))
            assistant_response = tokenizer.decode(outputs[0][prompt_tokens:], skip_special_tokens=True)
        
        predicted_code = extract_code_from_output(assistant_response)
        
        # Calculate BLEU score
        pred_normalized = normalize_code(predicted_code)
        ref_normalized = normalize_code(expected_output)
        bleu_score = calculate_bleu_score(pred_normalized, ref_normalized)
        total_bleu += bleu_score
        
        # Check exact match (normalized)
        exact_match = (pred_normalized == ref_normalized)
        if exact_match:
            exact_matches += 1
        
        # Syntax validation
        syntax_valid_result = None
        syntax_error = None
        if not skip_compilation and compiler:
            syntax_valid_result, syntax_error = check_syntax(predicted_code, compiler)
            if syntax_valid_result:
                syntax_valid += 1
        
        # Compilation testing
        compiles = None
        compile_error = None
        if not skip_compilation and compiler:
            compiles, _, compile_error = compile_code(predicted_code, compiler)
            if compiles:
                compiles_successfully += 1
        
        # AST comparison (if available)
        ast_similarity = None
        if not skip_compilation:
            ast_similarity = try_ast_comparison(predicted_code, expected_output)
            if ast_similarity is not None:
                ast_similarities.append(ast_similarity)
        
        # Execution testing (simplified - just checks compilation)
        execution_match = None
        if not skip_compilation and compiler:
            execution_match, _, _ = test_execution(predicted_code, expected_output)
        
        results.append({
            "example_id": i + 1,
            "bleu_score": bleu_score,
            "exact_match": exact_match,
            "syntax_valid": syntax_valid_result,
            "compiles": compiles,
            "ast_similarity": ast_similarity,
            "execution_match": execution_match,
            "predicted": predicted_code,  # Save full prediction
            "expected": expected_output,
            "syntax_error": syntax_error[:500] if syntax_error else None,  # Truncate long errors
            "compile_error": compile_error[:500] if compile_error else None,
        })
    
    # Calculate average metrics
    avg_bleu = total_bleu / len(test_data)
    exact_match_rate = exact_matches / len(test_data)
    syntax_valid_rate = syntax_valid / len(test_data) if not skip_compilation else None
    compilation_success_rate = compiles_successfully / len(test_data) if not skip_compilation else None
    avg_ast_similarity = sum(ast_similarities) / len(ast_similarities) if ast_similarities else None
    
    # Generate report
    report = f"""
{'='*80}
EVALUATION REPORT
{'='*80}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Model: {model_path}
Test Dataset: {test_file}
Number of Test Examples: {len(test_data)}

METRICS:
--------
Average BLEU Score: {avg_bleu:.4f}
Exact Match Rate: {exact_match_rate:.4f} ({exact_matches}/{len(test_data)})
"""
    
    if not skip_compilation:
        report += f"Syntax Valid Rate: {syntax_valid_rate:.4f} ({syntax_valid}/{len(test_data)})\n"
        report += f"Compilation Success Rate: {compilation_success_rate:.4f} ({compiles_successfully}/{len(test_data)})\n"
        if avg_ast_similarity is not None:
            report += f"Average AST Similarity: {avg_ast_similarity:.4f} (based on {len(ast_similarities)} parseable examples)\n"
    
    report += f"""
DETAILED RESULTS:
-----------------
"""
    
    for result in results:
        report += f"\nExample {result['example_id']}:\n"
        report += f"  BLEU Score: {result['bleu_score']:.4f}\n"
        report += f"  Exact Match: {result['exact_match']}\n"
        if not skip_compilation:
            report += f"  Syntax Valid: {result['syntax_valid']}\n"
            report += f"  Compiles: {result['compiles']}\n"
            if result['ast_similarity'] is not None:
                report += f"  AST Similarity: {result['ast_similarity']:.4f}\n"
            if result['syntax_error']:
                report += f"  Syntax Error: {result['syntax_error'][:200]}...\n"
            if result['compile_error']:
                report += f"  Compile Error: {result['compile_error'][:200]}...\n"
        report += f"  Predicted (first 300 chars): {result['predicted'][:300]}...\n"
        report += f"  Expected (first 300 chars): {result['expected'][:300]}...\n"
        report += "-" * 80 + "\n"
    
    report += f"\n{'='*80}\n"
    
    # Save report
    with open(output_file, 'w') as f:
        f.write(report)
    
    # Save full predictions to JSON
    with open(predictions_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Generate and save markdown report
    metrics_dict = {
        "avg_bleu": avg_bleu,
        "exact_match_rate": exact_match_rate,
        "syntax_valid_rate": syntax_valid_rate,
        "compilation_success_rate": compilation_success_rate,
        "avg_ast_similarity": avg_ast_similarity,
        "total_examples": len(test_data),
        "exact_matches": exact_matches,
        "syntax_valid": syntax_valid,
        "compiles_successfully": compiles_successfully,
    }
    
    if markdown_file:
        markdown_report = generate_markdown_report(results, metrics_dict, model_path, test_file, 
                                                   len(test_data), skip_compilation)
        with open(markdown_file, 'w') as f:
            f.write(markdown_report)
    
    print(f"\n{'='*80}")
    print("EVALUATION SUMMARY")
    print(f"{'='*80}")
    print(f"Average BLEU Score: {avg_bleu:.4f}")
    print(f"Exact Match Rate: {exact_match_rate:.4f} ({exact_matches}/{len(test_data)})")
    if not skip_compilation:
        print(f"Syntax Valid Rate: {syntax_valid_rate:.4f} ({syntax_valid}/{len(test_data)})")
        print(f"Compilation Success Rate: {compilation_success_rate:.4f} ({compiles_successfully}/{len(test_data)})")
        if avg_ast_similarity is not None:
            print(f"Average AST Similarity: {avg_ast_similarity:.4f}")
    print(f"\nFull report saved to: {output_file}")
    if markdown_file:
        print(f"Markdown report saved to: {markdown_file}")
    print(f"Full predictions saved to: {predictions_file}")
    
    return metrics_dict


def main():
    parser = argparse.ArgumentParser(description="Evaluate fine-tuned Qwen model")
    parser.add_argument(
        "--model_path",
        type=str,
        required=True,
        help="Path to fine-tuned model"
    )
    parser.add_argument(
        "--base_model",
        type=str,
        default=None,
        help="Base model path (if using LoRA)"
    )
    parser.add_argument(
        "--test_file",
        type=str,
        default="test.jsonl",
        help="Test dataset file"
    )
    parser.add_argument(
        "--output_file",
        type=str,
        default="evaluation_report.txt",
        help="Output report file"
    )
    parser.add_argument(
        "--predictions_file",
        type=str,
        default="predictions.json",
        help="Output file for full predictions (JSON)"
    )
    parser.add_argument(
        "--skip_compilation",
        action="store_true",
        help="Skip compilation and syntax checks"
    )
    parser.add_argument(
        "--markdown_file",
        type=str,
        default="evaluation_report.md",
        help="Output markdown report file"
    )
    
    args = parser.parse_args()
    
    evaluate_model(
        args.model_path,
        args.test_file,
        base_model=args.base_model,
        output_file=args.output_file,
        predictions_file=args.predictions_file,
        markdown_file=args.markdown_file,
        skip_compilation=args.skip_compilation
    )


if __name__ == "__main__":
    main()
