<div align="center">

# 🧭 Matrix Walker

**Reads a matrix and walks it row-wise, column-wise, in zigzag, spiral and diagonal order.**

<a href="https://github.com/fifthdivisionghost/matrix-walker/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/matrix-walker/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-22d3ee?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-22d3ee?style=flat-square">

<img src="assets/demo.svg" alt="Matrix Walker running in a terminal">

</div>

## ✨ Features

- Row-wise, column-wise, zigzag, spiral and diagonal walks
- Transpose, plus diagonal sums for square matrices
- Works on any rectangular matrix, including a single row or column

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/matrix-walker.git
cd matrix-walker
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`2-D lists` · `Nested loops` · `Boundary tracking` · `Transpose and rotation`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Prompts and printing |
| [`matrix.py`](matrix.py) | The logic, with no input or printing |
| [`test_matrix.py`](test_matrix.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
