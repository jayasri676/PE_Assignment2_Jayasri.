import ast


def explain_error(code):
    try:
        ast.parse(code)
        print("\nNo syntax error found!")
        print("The code is syntactically correct.")

    except SyntaxError as error:
        print("\nSyntax Error Detected!")
        print("Error:", error.msg)
        print("Line:", error.lineno)

        corrected_code = None

        if "was never closed" in error.msg:
            print("Explanation: A bracket or parenthesis is not closed.")
            print("Possible correction: Check (), [], or {}.")

            lines = code.splitlines()
            if lines:
                last_line = lines[-1]
                if last_line.count("(") > last_line.count(")"):
                    corrected_code = code + ")"

        elif "expected ':'" in error.msg:
            print("Explanation: A colon is missing at the end of a statement.")
            print("Possible correction: Add ':'.")

            lines = code.splitlines()
            if lines:
                last_line = lines[-1]
                if last_line.strip().startswith(("if ", "else", "elif ", "for ", "while ", "def ", "class ")):
                    corrected_code = code + ":"

        elif "unterminated string" in error.msg:
            print("Explanation: A quotation mark is missing.")
            print("Possible correction: Close the string with a quotation mark.")

        else:
            print("Explanation: The Python statement contains invalid syntax.")
            print("Possible correction: Check brackets, quotes, keywords, and operators.")

        print("\nSuggested Corrected Code:")

        if corrected_code:
            print(corrected_code)
        else:
            print("Please correct the error based on the explanation above.")


print("===================================")
print("          AI CODE DEBUGGER")
print("===================================")

print("\nEnter your Python code.")
print("Type END on a new line when finished.")

lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    lines.append(line)

code = "\n".join(lines)

print("\nYour Code:")
print(code)

explain_error(code)