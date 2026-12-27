class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = 0
        stack = [tokens[0]]
        i = 1
        while stack and i < len(tokens):
            while tokens[i].removeprefix("-").isdigit():
                stack.append(tokens[i])
                i += 1
            operand1 = stack.pop()
            operand2 = stack.pop()
            if(tokens[i] == "+"):
                stack.append(int(operand2) + int(operand1))
            elif(tokens[i] == "-"):
                stack.append(int(operand2) - int(operand1))
            elif(tokens[i] == "*"):
                stack.append(int(operand2) * int(operand1))
            elif(tokens[i] == "/"):
                stack.append(int(operand2) / int(operand1))
            i += 1
        for i in stack:
            res += int(i)
        return res
