import re

def detect_language(code: str):
    """
    Simple heuristic to detect the language of the code snippet.
    """
    # Strong indicators for Java
    if any(k in code for k in ['public class ', 'public static void main', 'System.out.println', 'import java.']):
        return 'java'
    
    # Strong indicators for C++
    if any(k in code for k in ['#include', 'std::', 'int main()', 'cout <<', 'cin >>']):
        return 'cpp'
    
    # Strong indicators for Python
    if 'def ' in code or 'import ' in code or 'print(' in code:
        # Check for colon at end of lines and indentation patterns
        if re.search(r':\s*$', code, re.MULTILINE):
            return 'python'
    
    # Strong indicators for JavaScript
    if any(k in code for k in ['function ', 'const ', 'let ', 'console.log', '=>', 'document.']):
        return 'javascript'
    
    return 'unknown'

def detect_errors(code: str):
    """
    Parses code to find syntax and logical errors based on language.
    """
    lang = detect_language(code)
    errors = []
    
    if lang == 'python':
        # Check for indentation consistency (very basic)
        lines = code.split('\n')
        for i, line in enumerate(lines):
            if line.strip().endswith(':') and i+1 < len(lines):
                next_line = lines[i+1]
                if next_line.strip() and not (next_line.startswith(' ') or next_line.startswith('\t')):
                    errors.append({
                        "line": i + 2,
                        "type": "IndentationError",
                        "message": "Expected an indented block after statement ending with ':'",
                        "severity": "high"
                    })
                    
    elif lang == 'java' or lang == 'cpp' or lang == 'javascript':
        # Check for missing semicolons (basic heuristic)
        lines = code.split('\n')
        for i, line in enumerate(lines):
            cleaned = line.strip()
            if cleaned and not cleaned.endswith(';') and not cleaned.endswith('{') and not cleaned.endswith('}') and not cleaned.startswith('//'):
                # Avoid false positives for keywords like 'if', 'for', 'while'
                if not any(cleaned.startswith(k) for k in ['if', 'for', 'while', 'class', 'public', 'private', 'import', '#include', 'using']):
                    errors.append({
                        "line": i + 1,
                        "type": "SyntaxError",
                        "message": "Possible missing semicolon at end of line.",
                        "severity": "medium"
                    })

    return {
        "language": lang,
        "errors": errors
    }
