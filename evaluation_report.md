# Model Evaluation Report

**Generated:** 2026-01-13 06:28:03

## Model Information

- **Model Path:** `./qwen_finetuned`
- **Test Dataset:** `test.jsonl`
- **Number of Test Examples:** 30

## Overall Metrics

| Metric | Value |
|--------|-------|
| **Average BLEU Score** | 0.2583 |
| **Exact Match Rate** | 0.0000 (0/30) |
| **Syntax Valid Rate** | 0.8000 (24/30) |
| **Compilation Success Rate** | 0.0000 (0/30) |

## Detailed Results

### Example 1

**BLEU Score:** 0.2728  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmpfgsc4das.c: In function ‘iir_filter’:
/tmp/tmpfgsc4das.c:10:26: error: ‘b’ undeclared (first use in this function)
   10 |         acc = (long long)b[0] * (long long)x[i];
      |                          ^
/tmp/tmpfgsc4das.c:10:26: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmpfgsc4das.c:19:31: error: ‘a’ undeclared (first use in this function)
   19 |             acc += (long long)a[j] * (long long)y[i-j];
      |                        
```

**Compile Error:**
```
/tmp/tmplhlk0ehj.c: In function ‘iir_filter’:
/tmp/tmplhlk0ehj.c:10:26: error: ‘b’ undeclared (first use in this function)
   10 |         acc = (long long)b[0] * (long long)x[i];
      |                          ^
/tmp/tmplhlk0ehj.c:10:26: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmplhlk0ehj.c:19:31: error: ‘a’ undeclared (first use in this function)
   19 |             acc += (long long)a[j] * (long long)y[i-j];
      |                        
```

**Predicted Code:**
```c
void iir_filter(const short *restrict x, short *restrict y, int n_samples) {
    int i;
    
    // Process each sample
    for (i = 0; i < n_samples; i++) {
        long long acc;
        int j;
        
        // Compute output sample
        acc = (long long)b[0] * (long long)x[i];
        
        // Add feedback terms
        for (j = 1; j < 4 && i >= j; j++) {
            acc += (long long)b[j] * (long long)x[i-j];
        }
        
        // Add feedforward terms
        for (j = 1; j ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 4-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 2

**BLEU Score:** 0.0000  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a,b) ((short)(((int)(a)*(int)(b))>>16))
#define _mpylh(a,b) ((int)(((long long)(a)*(long long)(b))>>32))
#define _sadd(a,b) ((a)+(b))
#define _ssub(a,b) ((a)-(b))
#define _smpy(a,b) ((int)(((long long)(a)*(long long)(b))>>16))

// IIR Filter: 2nd order filter
// Implements recursive filtering with feedback
// y[n] = b*x[n] + a*y[n-1]
// Uses fixed-point arithmetic

#include <stdint.h>

// Filter coefficients (example values)
// a[2]: feedback coefficients
// b[2]: feedforward coeff...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 2-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 3

**BLEU Score:** 0.3750  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h, 
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    int j;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0;
        for (j = 0; j < 16 && i >= j; j++) {
            acc += (long long)h[j] * (long long)x[i - j];
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 16-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 15
void fir_filter(const short *restrict x, const short *restrict h...
```

---

### Example 4

**BLEU Score:** 0.2980  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
long long vector_dot_product(const int *restrict a, 
                              const int *restrict b) {
    int i;
    long long sum = 0;
    
    for (i = 0; i < 64; i++) {
        sum += (long long)a[i] * (long long)b[i];
    }
    
    return sum;
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Vector Dot Product: 64 elements
// Computes sum(a[i] * b[i]) for i=0 to 63
long long vector_dot_product(const int *restrict a, 
                ...
```

---

### Example 5

**BLEU Score:** 0.1544  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void iir_filter(const short *restrict x, short *restrict y, int n_samples) {
    int i;
    long long tmp;
    short a[2], b[2];
    
    // Initialize filter coefficients (example values)
    b[0] = 0x4000;  // 0.5 in Q15
    b[1] = 0x4000;  // 0.5 in Q15
    a[0] = 0x4000;  // 0.5 in Q15
    a[1] = 0x4000;  // 0.5 in Q15
    
    for (i = 0; i < n_samples; i++) {
        if (i == 0) {
            // First sample: direct feedforward
            tmp = (long long)b[0] * (long long)x[i];
         ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 2-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 6

**BLEU Score:** 0.0012  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmpkawoex07.c: In function ‘iir_filter_init’:
/tmp/tmpkawoex07.c:4:9: error: ‘x_state’ undeclared (first use in this function)
    4 |         x_state[i] = 0;
      |         ^~~~~~~
/tmp/tmpkawoex07.c:4:9: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmpkawoex07.c:5:9: error: ‘y_state’ undeclared (first use in this function)
    5 |         y_state[i] = 0;
      |         ^~~~~~~

```

**Compile Error:**
```
/tmp/tmpy_all7a8.c: In function ‘iir_filter_init’:
/tmp/tmpy_all7a8.c:4:9: error: ‘x_state’ undeclared (first use in this function)
    4 |         x_state[i] = 0;
      |         ^~~~~~~
/tmp/tmpy_all7a8.c:4:9: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmpy_all7a8.c:5:9: error: ‘y_state’ undeclared (first use in this function)
    5 |         y_state[i] = 0;
      |         ^~~~~~~

```

**Predicted Code:**
```c
void iir_filter_init(void) {
    int i;
    for (i = 0; i < 2; i++) {
        x_state[i] = 0;
        y_state[i] = 0;
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 2-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 7

**BLEU Score:** 0.1746  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h,
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        if (i >= 1) acc += (long long)h[0] * (long long)x[i-1];
        if (i >= 2) acc += (long long)h[1] * (long long)x[i-2];
        if (i >= 3) acc += (long long)h[2] * (long long)x[i-3];
        if (i >= 4) acc += (long long)h[3] * (long long)x[i-4];
        if (i >= 5) acc += (long l...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 4-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 3
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 8

**BLEU Score:** 0.2159  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmpb0him8ou.c: In function ‘iir_filter’:
/tmp/tmpb0him8ou.c:8:36: error: ‘b’ undeclared (first use in this function)
    8 |         long long acc = (long long)b[0] * (long long)x[i];
      |                                    ^
/tmp/tmpb0him8ou.c:8:36: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmpb0him8ou.c:20:35: error: ‘a’ undeclared (first use in this function)
   20 |                 acc += (long long)a[j] * (long long)y[i-j];
      |  
```

**Compile Error:**
```
/tmp/tmporpn2_6m.c: In function ‘iir_filter’:
/tmp/tmporpn2_6m.c:8:36: error: ‘b’ undeclared (first use in this function)
    8 |         long long acc = (long long)b[0] * (long long)x[i];
      |                                    ^
/tmp/tmporpn2_6m.c:8:36: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmporpn2_6m.c:20:35: error: ‘a’ undeclared (first use in this function)
   20 |                 acc += (long long)a[j] * (long long)y[i-j];
      |  
```

**Predicted Code:**
```c
void iir_filter(const short *restrict x, short *restrict y, 
                int n_samples) {
    int i;
    
    // Process each sample
    for (i = 0; i < n_samples; i++) {
        int j;
        long long acc = (long long)b[0] * (long long)x[i];
        
        // Apply FIR part
        for (j = 1; j < 4; j++) {
            if (i >= j) {
                acc += (long long)b[j] * (long long)x[i-j];
            }
        }
        
        // Apply IIR part
        for (j = 1; j < 4; j++) {
   ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 4-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 9

**BLEU Score:** 0.3316  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a,b) ((short)(((int)(a)*(int)(b))>>16))
#define _mpylh(a,b) ((int)(((long long)(a)*(long long)(b))>>32))

// Vector Dot Product: 32 elements
// Computes sum(a[i]*b[i]) for i=0 to 31
// Implements: dot_product(a, b) = sum(a[i]*b[i])
int vector_dot_product(const short *restrict a, 
                              const short *restrict b) {
    int i;
    int sum = 0;
    for (i = 0; i < 32; i++) {
        sum += (int)a[i] * (int)b[i];
    }
    return sum;
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Vector Dot Product: 32 elements
// Computes sum(a[i] * b[i]) for i=0 to 31
int vector_dot_product(const short *restrict a, 
                    ...
```

---

### Example 10

**BLEU Score:** 0.4249  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void matrix_multiply(const int *restrict A, const int *restrict B, int *restrict C) {
    int i, j, k;
    long long temp;
    
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 8; j++) {
            temp = 0;
            for (k = 0; k < 8; k++) {
                temp += (long long)A[i * 8 + k] * (long long)B[k * 8 + j];
            }
            C[i * 8 + j] = (int)(temp >> 15);  // Scale down
        }
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[8][8] * B[8][16] = C[8][16]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 7
void matrix_multiply(const int *restrict A, cons...
```

---

### Example 11

**BLEU Score:** 0.3543  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h, 
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    int j;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        for (j = 0; j < 8 && i >= j; j++) {
            acc += (long long)h[j] * (long long)x[i - j];
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 8-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 7
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 12

**BLEU Score:** 0.3647  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void conv1d(const short *restrict x, const short *restrict k, 
            short *restrict y) {
    int i, j;
    long long acc;
    
    for (i = 0; i < 32; i++) {
        acc = 0;
        for (j = 0; j < 9; j++) {
            if (i + j >= 9 && i + j < 41) {
                acc += (long long)k[j] * (long long)x[i + j - 4];
            }
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// 1D Convolution: kernel size 9, input size 32
// y[i] = sum(k[j] * x[i+j]) for j=0 to 8
void conv1d(const short *restrict x, const short *restric...
```

---

### Example 13

**BLEU Score:** 0.0552  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmp2ui552d7.c:1:23: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                       ^~~~~~~
/tmp/tmp2ui552d7.c:1:44: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                                            ^~~~~~~
/tmp/tmp2ui552d7.c:1:1: note: ‘int16_t’ is defined in header ‘<stdint.h>’; did you forget to ‘#include <stdint.h>’?
  +++ |+#include <stdin
```

**Compile Error:**
```
/tmp/tmpqkz7gsjv.c:1:23: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                       ^~~~~~~
/tmp/tmpqkz7gsjv.c:1:44: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                                            ^~~~~~~
/tmp/tmpqkz7gsjv.c:1:1: note: ‘int16_t’ is defined in header ‘<stdint.h>’; did you forget to ‘#include <stdint.h>’?
  +++ |+#include <stdin
```

**Predicted Code:**
```c
void iir_filter(const int16_t *restrict x, int16_t *restrict y, 
                int n_samples) {
    int i;
    int64_t acc;
    
    for (i = 0; i < n_samples; i++) {
        acc = (int64_t)x[i] * (int64_t)b[0];
        
        if (i > 0) {
            acc += (int64_t)y[i-1] * (int64_t)a[0];
        }
        
        y[i] = (int16_t)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 6-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 14

**BLEU Score:** 0.1225  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[8][4] * B[4][4] = C[8][4]
// C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-opti...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[8][4] * B[4][4] = C[8][4]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 3
void matrix_multiply(const int *restrict A, const ...
```

---

### Example 15

**BLEU Score:** 0.3249  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h,
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        if (i >= 0) acc += (long long)h[0] * (long long)x[i];
        if (i >= 1) acc += (long long)h[1] * (long long)x[i-1];
        if (i >= 2) acc += (long long)h[2] * (long long)x[i-2];
        if (i >= 3) acc += (long long)h[3] * (long long)x[i-3];
        y[i] = (short)(acc >> 15);
 ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 4-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 3
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 16

**BLEU Score:** 0.3316  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a,b) ((short)(((int)(a)*(int)(b))>>16))
#define _mpylh(a,b) ((int)(((long long)(a)*(long long)(b))>>32))

// Vector Dot Product: 32 elements
// Computes sum(a[i]*b[i]) for i=0 to 31
// Implements: dot_product(a, b) = sum(a[i]*b[i])
int vector_dot_product(const short *restrict a, 
                              const short *restrict b) {
    int i;
    int sum = 0;
    for (i = 0; i < 32; i++) {
        sum += (int)a[i] * (int)b[i];
    }
    return sum;
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Vector Dot Product: 32 elements
// Computes sum(a[i] * b[i]) for i=0 to 31
int vector_dot_product(const short *restrict a, 
                    ...
```

---

### Example 17

**BLEU Score:** 0.3543  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h,
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    int j;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        for (j = 0; j < 8 && i >= j; j++) {
            acc += (long long)h[j] * (long long)x[i - j];
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 8-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 7
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 18

**BLEU Score:** 0.3088  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h, 
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    
    for (i = 0; i < n_samples; i++) {
        acc = (long long)h[0] * (long long)x[i];
        if (i > 0) acc += (long long)h[1] * (long long)x[i-1];
        if (i > 1) acc += (long long)h[2] * (long long)x[i-2];
        if (i > 2) acc += (long long)h[3] * (long long)x[i-3];
        if (i > 3) acc += (long long)h[4] * (long long)x[i-4];
       ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 8-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 7
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 19

**BLEU Score:** 0.2476  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmpt2_rqmep.c:1:23: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                       ^~~~~~~
/tmp/tmpt2_rqmep.c:1:44: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                                            ^~~~~~~
/tmp/tmpt2_rqmep.c:1:1: note: ‘int16_t’ is defined in header ‘<stdint.h>’; did you forget to ‘#include <stdint.h>’?
  +++ |+#include <stdin
```

**Compile Error:**
```
/tmp/tmp17i4b9ru.c:1:23: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                       ^~~~~~~
/tmp/tmp17i4b9ru.c:1:44: error: unknown type name ‘int16_t’
    1 | void iir_filter(const int16_t *restrict x, int16_t *restrict y,
      |                                            ^~~~~~~
/tmp/tmp17i4b9ru.c:1:1: note: ‘int16_t’ is defined in header ‘<stdint.h>’; did you forget to ‘#include <stdint.h>’?
  +++ |+#include <stdin
```

**Predicted Code:**
```c
void iir_filter(const int16_t *restrict x, int16_t *restrict y, 
                int n_samples) {
    int i;
    
    // Initialize filter history (not shown for brevity)
    
    for (i = 0; i < n_samples; i++) {
        int j;
        long long acc = 0;
        
        // Apply FIR part: sum(b[k]*x[n-k])
        for (j = 0; j < 6 && i >= j; j++) {
            acc += (long long)b[j] * (long long)x[i - j];
        }
        
        // Apply IIR part: sum(a[k]*y[n-k])
        for (j = 0; j < 6 ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 6-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 20

**BLEU Score:** 0.3316  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a,b) ((short)(((int)(a)*(int)(b))>>16))
#define _mpylh(a,b) ((int)(((long long)(a)*(long long)(b))>>32))

// Vector Dot Product: 64 elements
// Computes sum(a[i] * b[i]) for i=0 to 63
// Implements: dot_product(a, b) = sum(a[i]*b[i])
int vector_dot_product(const short *restrict a, 
                              const short *restrict b) {
    int i;
    int sum = 0;
    for (i = 0; i < 64; i++) {
        sum += (int)a[i] * (int)b[i];
    }
    return sum;
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Vector Dot Product: 64 elements
// Computes sum(a[i] * b[i]) for i=0 to 63
int vector_dot_product(const short *restrict a, 
                    ...
```

---

### Example 21

**BLEU Score:** 0.3249  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h,
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        if (i >= 0) acc += (long long)h[0] * (long long)x[i];
        if (i >= 1) acc += (long long)h[1] * (long long)x[i-1];
        if (i >= 2) acc += (long long)h[2] * (long long)x[i-2];
        if (i >= 3) acc += (long long)h[3] * (long long)x[i-3];
        y[i] = (short)(acc >> 15);
 ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 4-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 3
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 22

**BLEU Score:** 0.3750  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h,
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    int j;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0;
        for (j = 0; j < 32 && i >= j; j++) {
            acc += (long long)h[j] * (long long)x[i - j];
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 32-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 31
void fir_filter(const short *restrict x, const short *restrict h...
```

---

### Example 23

**BLEU Score:** 0.1977  
**Exact Match:** ❌  
**Syntax Valid:** ❌  
**Compiles:** ❌  

**Syntax Error:**
```
/tmp/tmp8bx85a3m.c: In function ‘iir_filter’:
/tmp/tmp8bx85a3m.c:6:36: error: ‘b’ undeclared (first use in this function)
    6 |         long long acc = (long long)b[0] * (long long)x[i];
      |                                    ^
/tmp/tmp8bx85a3m.c:6:36: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmp8bx85a3m.c:9:31: error: ‘a’ undeclared (first use in this function)
    9 |             acc += (long long)a[0] * (long long)y[i-1];
      |       
```

**Compile Error:**
```
/tmp/tmppm_viu3g.c: In function ‘iir_filter’:
/tmp/tmppm_viu3g.c:6:36: error: ‘b’ undeclared (first use in this function)
    6 |         long long acc = (long long)b[0] * (long long)x[i];
      |                                    ^
/tmp/tmppm_viu3g.c:6:36: note: each undeclared identifier is reported only once for each function it appears in
/tmp/tmppm_viu3g.c:9:31: error: ‘a’ undeclared (first use in this function)
    9 |             acc += (long long)a[0] * (long long)y[i-1];
      |       
```

**Predicted Code:**
```c
void iir_filter(const short *restrict x, short *restrict y, 
                int n_samples) {
    int i;
    
    for (i = 0; i < n_samples; i++) {
        long long acc = (long long)b[0] * (long long)x[i];
        
        if (i > 0) {
            acc += (long long)a[0] * (long long)y[i-1];
        }
        
        if (i > 1) {
            acc += (long long)a[1] * (long long)y[i-2];
        }
        
        if (i > 2) {
            acc += (long long)a[2] * (long long)y[i-3];
        }
     ...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 4-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 24

**BLEU Score:** 0.4625  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void conv1d(const short *restrict x, const short *restrict k, 
            short *restrict y) {
    int i, j;
    long long acc;
    
    for (i = 0; i < 32; i++) {
        acc = 0;
        for (j = 0; j < 9; j++) {
            int idx = i + j - 4;
            if (idx >= 0 && idx < 32) {
                acc += (long long)k[j] * (long long)x[idx];
            }
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// 1D Convolution: kernel size 9, input size 32
// y[i] = sum(k[j] * x[i+j]) for j=0 to 8
void conv1d(const short *restrict x, const short *restric...
```

---

### Example 25

**BLEU Score:** 0.4405  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void matrix_multiply(const short *restrict A, const short *restrict B, 
                     short *restrict C) {
    int i, j, k;
    long long sum;
    
    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            sum = 0;
            for (k = 0; k < 16; k++) {
                sum += (long long)A[i * 16 + k] * (long long)B[k * 4 + j];
            }
            C[i * 4 + j] = (short)(sum >> 15);
        }
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[4][16] * B[16][4] = C[4][4]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 15
void matrix_multiply(const short *restrict A, c...
```

---

### Example 26

**BLEU Score:** 0.4249  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void matrix_multiply(const int *restrict A, const int *restrict B, 
                     int *restrict C) {
    int i, j, k;
    long long temp;
    
    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            temp = 0;
            for (k = 0; k < 4; k++) {
                temp += (long long)A[i * 4 + k] * (long long)B[k * 4 + j];
            }
            C[i * 4 + j] = (int)(temp >> 15);
        }
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[4][4] * B[4][16] = C[4][16]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 3
void matrix_multiply(const int *restrict A, cons...
```

---

### Example 27

**BLEU Score:** 0.3543  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
void fir_filter(const short *restrict x, const short *restrict h, 
                short *restrict y, int n_samples) {
    int i;
    long long acc;
    int j;
    
    for (i = 0; i < n_samples; i++) {
        acc = 0LL;
        for (j = 0; j < 8 && i >= j; j++) {
            acc += (long long)h[j] * (long long)x[i - j];
        }
        y[i] = (short)(acc >> 15);
    }
}
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// FIR Filter: 8-tap filter
// Implements y[n] = sum(h[k] * x[n-k]) for k=0 to 7
void fir_filter(const short *restrict x, const short *restrict h, ...
```

---

### Example 28

**BLEU Score:** 0.0000  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a,b) ((short)(((int)(a)*(int)(b))>>16))
#define _mpylh(a,b) ((int)(((long long)(a)*(long long)(b))>>32))
#define _sadd(a,b) ((a)+(b))
#define _ssub(a,b) ((a)-(b))
#define _smpy(a,b) ((int)(((long long)(a)*(long long)(b))>>16))

// IIR Filter: 2nd order filter
// Implements recursive filtering with feedback
// y[n] = b*x[n] + a*y[n-1]
// Uses fixed-point arithmetic

#include <stdint.h>

// Filter coefficients (example values)
// a[2]: feedback coefficients
// b[2]: feedforward coeff...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// IIR Filter: 2-th order filter
// Implements recursive filtering with feedback
void iir_filter(const short *restrict x, short *restrict y, int n_...
```

---

### Example 29

**BLEU Score:** 0.0027  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 15))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[4][4] * B[4][4] = C[4][4]
// C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[4][4] * B[4][16] = C[4][16]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 3
void matrix_multiply(const short *restrict A, co...
```

---

### Example 30

**BLEU Score:** 0.1225  
**Exact Match:** ❌  
**Syntax Valid:** ✅  
**Compiles:** ❌  

**Compile Error:**
```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/11/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status

```

**Predicted Code:**
```c
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[8][4] * B[4][4] = C[8][4]
// C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-optimized C6000-opti...
```

**Expected Code:**
```c

// Mock TI C6000 intrinsics for compilation compatibility
#define _mpy(a, b) ((a) * (b))
#define _mpyh(a, b) ((short)(((int)(a) * (int)(b)) >> 16))
#define _mpylh(a, b) ((int)(((long long)(a) * (long long)(b)) >> 32))
#define _sadd(a, b) ((a) + (b))
#define _ssub(a, b) ((a) - (b))
#define _smpy(a, b) ((int)(((long long)(a) * (long long)(b)) >> 16))

// Matrix Multiply: A[8][4] * B[4][4] = C[8][4]
// C[i][j] = sum(A[i][k] * B[k][j]) for k=0 to 3
void matrix_multiply(const int *restrict A, const ...
```

---

