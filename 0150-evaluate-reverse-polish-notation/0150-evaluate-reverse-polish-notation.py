class Solution:
    def evalRPN(self, tokens):
        stack = []

        for token in tokens:
            if token in ["+", "-", "*", "/"]:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    result = a + b

                elif token == "-":
                    result = a - b

                elif token == "*":
                    result = a * b

                else:
                    sign = -1 if (a < 0) != (b < 0) else 1
                    result = sign * (abs(a) // abs(b))

                stack.append(result)

            else:
                stack.append(int(token))

        return stack.pop()