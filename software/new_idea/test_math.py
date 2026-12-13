
import ast
import operator
import re

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

def calculate(expression):
    expression = expression.replace("×", "*").replace("÷", "/")
    expression = expression.strip().rstrip("?")

    try:
        tree = ast.parse(expression, mode="eval")

        def solve(node):
            if isinstance(node, ast.Expression):
                return solve(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value
                raise ValueError("Only numbers are supported")

            if isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")

                left = solve(node.left)
                right = solve(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large")

                result = operation(left, right)

                if abs(result) > 1e100:
                    raise ValueError("Result is too large")

                return result

            if isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")
                return operation(solve(node.operand))

            raise ValueError("Invalid mathematical expression")

        return solve(tree)

    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero")
    except (SyntaxError, OverflowError, TypeError):
        raise ValueError("Invalid mathematical expression")
from core.math_engine import calculate

tests = [
    "25 * 4",
    "100 / 5",
    "50 + 25",
    "12 ** 2",
    "100 - 35"
]

for expression in tests:
    print(expression, "=", calculate(expression))