import ast

def parse_code(code):
    try:
        tree = ast.parse(code)
        formatted_code = ast.unparse(tree)
        return formatted_code
    except Exception as e:
        return f"Error: {e}"
