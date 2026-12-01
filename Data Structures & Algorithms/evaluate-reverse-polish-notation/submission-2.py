class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            
            if t in "+-*/":
                operand2 = int(stack.pop())
                operand1 = int(stack.pop())
                
                if t == "+":
                    stack.append(operand1 + operand2)
                elif t == "-":
                    stack.append(operand1 - operand2)
                elif t == "*": 
                    stack.append(operand1 * operand2)
                elif t == "/":
                    stack.append(int(operand1 / operand2))
            else:
                stack.append(int(t))

        return stack[0]
