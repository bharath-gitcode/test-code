# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A small Python learning project made of standalone scripts. It uses only the standard library, and has no build step, linter or test suite.

- `SimpleMath.py`: arithmetic functions, plus a demo under `if __name__ == "__main__":`
- `HelloWorld.py`: a single `print` statement that runs on import

The git root is this `source/` folder. The parent `Utilities/` folder holds the IntelliJ project files and is not under version control.

## Commands

Run from this folder:

```
python SimpleMath.py
python HelloWorld.py
```

Check a single function without running the demo:

```
python -c "import SimpleMath as m; print(m.power(2, 3))"
```

## Conventions in SimpleMath.py

- `divide`, `modulus` and `power` return `None` when the result is undefined (such as division by zero) instead of raising an error. `power` also returns `None` for complex results and float overflow.
- Each function has a matching pair of `print` lines in the demo block: a label, then the result.
