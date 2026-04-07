# COP 4533 — Assignment 3: Highest Value Longest Common Subsequence (HVLCS)

**Student Name:** Ilan Danial  
**UFID:** 51879329

---

## Repository Structure

```
assign3/
├── src/
│   ├── hvlcs.py
│   ├── generate_inputs.py
│   └── benchmark.py
├── data/
│   ├── example.in
│   ├── example.out
│   ├── test_01.in ... test_10.in
│   └── runtime_graph.png
└── README.md
```

---

## Build / Dependencies

No compilation required. The solver is written in **Python 3** and uses only the standard library.

For benchmarking with graph output, `matplotlib` is needed:

```bash
pip3 install matplotlib
```

---

## How to Run

### Run on a single input file

```bash
python3 src/hvlcs.py <input_file>
```

**Example:**

```bash
python3 src/hvlcs.py data/example.in
```

**Expected output:**

```
9
cb
```

### Generate test inputs (10 files with string lengths 25–750)

```bash
python3 src/generate_inputs.py
```

### Run benchmarks and generate the runtime graph

```bash
python3 src/benchmark.py
```

This prints timing results and saves a graph to `data/runtime_graph.png`.

---

## Input / Output Format

### Input

```
K
x1 v1
x2 v2
...
xK vK
A
B
```

- `K` — number of characters in the alphabet
- Each of the next `K` lines has a character and its integer value
- `A` — first string
- `B` — second string

### Output

```
<maximum value>
<one optimal subsequence>
```

---

## Example

**Input** (`data/example.in`):

```
3
a 2
b 4
c 5
aacb
caab
```

**Output** (`data/example.out`):

```
9
cb
```

Verification: Val(cb) = v(c) + v(b) = 5 + 4 = 9.

---

## Assumptions

- All characters in strings A and B appear in the alphabet definition.
- Character values are nonnegative integers.
- Python 3.8+ is available.
- `matplotlib` is needed only for graph generation, not for the core solver.

---

## Question 1: Empirical Comparison

Ten test files were generated with string lengths ranging from 25 to 750. The runtime graph is saved to `data/runtime_graph.png`.

![Runtime Graph](data/runtime_graph.png)

The graph shows that runtime grows quadratically as input size increases, which matches the expected behavior of the dynamic programming approach.

---

## Question 2: Recurrence Equation

We build a table dp where dp[i][j] stores the maximum value of any common subsequence using the first i characters of A and the first j characters of B.

**Base cases:** If either string is empty, the value is zero. So dp[0][j] and dp[i][0] are both zero for all i and j.

**Recurrence:** If the i-th character of A equals the j-th character of B, we match them and add that character's value to the best solution for the remaining prefixes: dp[i][j] = dp[i-1][j-1] + value of that character. Otherwise, we skip one character from either A or B and take whichever gives a higher value: dp[i][j] = max(dp[i-1][j], dp[i][j-1]).

This is correct because every common subsequence either includes or excludes each character. When two characters match, including them is at least as good as skipping. When they do not match, at least one must be skipped, so we try both options and keep the better one.

---

## Question 3: Big-Oh

**Pseudocode:**

```
HVLCS(A, B, v):
    n = length of A
    m = length of B
    create a table dp of size (n+1) by (m+1), all zeros

    for i from 1 to n:
        for j from 1 to m:
            if A[i] equals B[j]:
                dp[i][j] = dp[i-1][j-1] + v(A[i])
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[n][m]
```

The algorithm uses two nested loops over strings of length n and m, doing constant work per entry. The total runtime is O(n times m). The space used is also O(n times m) for the table. Reconstructing the subsequence by tracing back through the table takes O(n + m) additional time.
