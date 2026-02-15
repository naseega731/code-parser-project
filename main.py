from code_parser import parse_code
from ai_suggester import get_ai_feedback

if __name__ == "__main__":
    print("Enter your Python code (type END to finish):")

    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)

    user_code = "\n".join(lines)

    formatted_code = parse_code(user_code)
    print("\nFormatted Code:\n")
    print(formatted_code)

    feedback = get_ai_feedback(formatted_code)
    print("\nAI Suggestions:\n")
    print(feedback)

