def is_balanced(expression):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != pairs[char]:
                return "Not Balanced"
            stack.pop()
    return "Balanced" if not stack else "Not Balanced"


# Demo
print(is_balanced("(a+b)*(c+d)"))   # Balanced
print(is_balanced("(a+b)*(c+d"))    # Not Balanced
