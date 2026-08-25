'''
You are given an array of strings tokens that represents a valid arithmetic expression in Reverse Polish Notation.
Return the integer that represents the evaluation of the expression.
The operands may be integers or the results of other operations
The operators include '+', '-', '*', and '/'.
Assume that division between integers always truncates toward zero. (floor division (//))
len(tokens) >= 1
tokens[i] can be 0
assume there are always 2 operands

example:
[1, 2, +, 3, *, 4, -]
[1, +] -> no

[4, 13, 5, /, +] = 4 + (13 // 5)
[10, 6, 9, 3, +, -11, *, /, *, 17, +, 5, +]
9 + 3 = 12
10, 6, 12, -11 - > 10, 6, -132 - > 10, 0


left -> right:
    we want to evaluate the first operator we see -> result will be used for the next operator

use a stack to keep track of the operands
'''

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        if len(tokens) == 1:
            return int(tokens[0])
        
        operands = [] #stack
        operators = ("+", "*", "-", "/")
        for token in tokens:
            if token in operators:
                res = 0
                if token == "+":
                    res = operands[-2] + operands[-1]
                elif token == "*":
                    res = operands[-2] * operands[-1]
                elif token == "/":
                    res = int(operands[-2] / operands[-1])
                elif token == "-":
                    res = operands[-2] - operands[-1]
                operands.pop()
                operands.pop()
                print(res, operands)
                operands.append(res)
            else:
                operands.append(int(token))
                
        return operands[0]

