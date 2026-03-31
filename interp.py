import sys
import os
import argparse
from iexxu.iexxu import IexxuTranslator

def main():
    VERSION = "Iexxu Programming Language 0.9.0"
    USAGE = """
    iexxu {file}
    -a {About}
    -h (help)"""

    parser = argparse.ArgumentParser(
        prog="Iexxu",
        description=VERSION,
        usage=USAGE,
        add_help=False,
        prefix_chars='-=' 
    )
    
    parser.add_argument("file", nargs="?", help="The .fu file to execute")
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("=a", action="store_true", dest="about")

    if len(sys.argv) == 1:
        print(f"\n{VERSION}")
        print(f"usage: {USAGE}")
        print("\nNo file selected.")
        return

    args = parser.parse_args()

    if args.help:
        print(f"\n{VERSION}")
        print(f"usage: {USAGE}")
        return

    if args.about:
        print(f"\n{VERSION}")
        print("Iexxu is a brace-based Pythonic language.")
        print("Developed for modern, structured logic.")
        return

    if args.file:
        file_path = args.file
       

        if not os.path.exists(file_path):
            print(f"Error: File {file_path} not found.")
            return

        with open(file_path, 'r') as f:
            source_code = f.read()

        translator = IexxuTranslator()
        
        try:
            py_code = translator.translate(source_code, file_path)
            exec(py_code, {"__name__": "__main__", "__builtins__": __builtins__})
        except Exception as e:
            exc_type, exc_value, exc_traceback = sys.exc_info()
            tb = exc_traceback
            while tb and tb.tb_next:
                tb = tb.tb_next
            
            line_no = tb.tb_lineno if tb else 1
            source_lines = source_code.splitlines()
            error_line_content = source_lines[line_no - 1] if line_no <= len(source_lines) else "End of file"

            translator.raise_error(
                file_path, 
                type(e).__name__, 
                str(e), 
                line_num=line_no, 
                line_content=error_line_content
            )

if __name__ == "__main__":
    main()