import re
import sys
import datetime

class IexxuTranslator:
    def __init__(self):
        self.keywords = [
            (r'\bpublic class\b', 'class'),
            (r'\bfrom\b', 'import'),
            (r'\bfn\b', 'def'),
        ]
        # ANSI Color Codes
        self.BLUE = "\033[34m"      # Dark Blue
        self.L_BLUE = "\033[94m"    # Light Blue
        self.RED = "\033[31m"       # Red
        self.YELLOW = "\033[33m"    # Yellow
        self.RESET = "\033[0m"      # Reset

    def translate(self, code, filename):
        if "public class" not in code:
            self.raise_error(filename, "SyntaxError", "Iexxu code must contain at least one 'public class'.")

        translated_lines = []
        indent_level = 0
        lines = code.split('\n')

        for i, line in enumerate(lines):
            line_num = i + 1
            original_line = line 
            
            processed_line = line
            for pattern, replacement in self.keywords:
                processed_line = re.sub(pattern, replacement, processed_line)
            
            # Smart Import Fix
            processed_line = re.sub(r'^import\s+(.+?)\s+import\s+(.+)', r'from \1 import \2', processed_line.strip())

            stripped = processed_line.strip()
            
            try:
                if stripped == '}':
                    indent_level = max(0, indent_level - 1)
                    continue
                elif '}' in stripped:
                    indent_level -= stripped.count('}')
                    stripped = stripped.replace('}', '').strip()

                is_standalone = (stripped == '{')
                has_opening = '{' in stripped
                
                if has_opening:
                    stripped = stripped.replace('{', '').strip()
                    if stripped and not stripped.endswith(':'):
                        stripped += ":"

                if stripped:
                    current_p_indent = max(0, indent_level)
                    translated_lines.append("    " * current_p_indent + stripped)
                
                if has_opening and not is_standalone:
                    indent_level += 1
                    
            except Exception as e:
                self.raise_error(filename, type(e).__name__, str(e), line_num, original_line)

        return "\n".join(translated_lines)

    def raise_error(self, filename, error_type, message, line_num=None, line_content=None):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        header = (
            f"{self.BLUE}{filename}{self.RESET}:"
            f"{self.L_BLUE}{now}{self.RESET}:"
            f"{self.RED}problem{self.RESET}:"
            f"{self.YELLOW}{error_type} -> {message}{self.RESET}"
        )
        print(header)
        if line_num is not None and line_content is not None:
            print(f"  {self.L_BLUE}{line_num}{self.RESET} | {line_content}")
            print(f"    {self.RED}* {self.RESET}^ here")
        sys.exit(1)