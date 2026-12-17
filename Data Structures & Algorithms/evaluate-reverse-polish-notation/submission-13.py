import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }

        stack = []
        if len(tokens) == 1:
            return int(tokens[0])
        for i in range (len(tokens)):
            if tokens[i] not in ops.keys():
                stack.append(tokens[i])
            else:
                m1 = int(stack.pop())
                m2 = int(stack.pop())

                result = int(ops[tokens[i]](m2, m1))
                stack.append(result)
        return result




        