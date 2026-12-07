OPS = {'-', '+', '/', '*'}

def perform_op(op, l_op, r_op):
    if op == '-':
        return l_op - r_op
    elif op == '+':
        return l_op + r_op
    elif op == '/':
        return l_op / r_op
    elif op == '*':
        print(l_op * r_op)
        return l_op * r_op

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            stack.append(token)
            if token in OPS:
                operator = stack.pop()
                right_operand = int(stack.pop())
                left_operand = int(stack.pop())
                stack.append(perform_op(operator, left_operand, right_operand))

        return int(stack[-1])