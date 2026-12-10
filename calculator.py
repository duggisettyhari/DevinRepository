"""Core arithmetic logic for the calculator app.

Expressions are parsed with the `ast` module and evaluated via an explicit
operator whitelist instead of `eval`, so only basic arithmetic is permitted.
"""

import ast
import operator

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}

_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _eval_node(node):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("Only numeric constants are allowed")
        return node.value
    if isinstance(node, ast.BinOp):
        op = _BINARY_OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError("Unsupported operator")
        return op(_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp):
        op = _UNARY_OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError("Unsupported unary operator")
        return op(_eval_node(node.operand))
    raise ValueError("Unsupported expression")


def evaluate(expression):
    """Evaluate a basic arithmetic expression string.

    Supports +, -, *, /, %, parentheses, and unary +/-. Returns an int when the
    result is a whole number, otherwise a float.

    Raises ValueError for malformed or disallowed expressions and
    ZeroDivisionError for division/modulo by zero.
    """
    expression = expression.strip()
    if not expression:
        raise ValueError("Empty expression")
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Malformed expression") from exc
    result = _eval_node(tree)
    if isinstance(result, float) and result.is_integer():
        return int(result)
    return result
