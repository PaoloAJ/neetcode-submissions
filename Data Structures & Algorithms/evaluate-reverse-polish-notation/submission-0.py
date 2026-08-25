class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []
        for token in tokens:
            try:
                num = int(token)
                numbers.append(num)
            except ValueError:
                op1 = numbers.pop()
                op2 = numbers.pop()
                if token == '+':
                    numbers.append(op1 + op2)
                elif token == '-':
                    numbers.append(op2 - op1)
                elif token == '*':
                    numbers.append(op1 * op2)
                elif token == '/':
                    numbers.append(int(op2 / op1))
        

        return numbers[0]