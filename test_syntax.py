#!/usr/bin/env python3
"""Quick syntax check for main.py"""

import ast
import sys

def check_syntax(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        ast.parse(code)
        print(f"✓ {filepath} - Syntax OK")
        return True
    except SyntaxError as e:
        print(f"✗ {filepath} - Syntax Error:")
        print(f"  Line {e.lineno}: {e.msg}")
        print(f"  {e.text}")
        return False
    except Exception as e:
        print(f"✗ {filepath} - Error: {e}")
        return False

if __name__ == "__main__":
    files_to_check = ["main.py", "render_title.py"]
    all_ok = True
    
    for f in files_to_check:
        if not check_syntax(f):
            all_ok = False
    
    if all_ok:
        print("\n✓ All files syntax check passed!")
        sys.exit(0)
    else:
        print("\n✗ Some files have syntax errors!")
        sys.exit(1)
