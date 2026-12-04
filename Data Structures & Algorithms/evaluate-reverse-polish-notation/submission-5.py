# import math
# class Solution:
#     def evalRPN(self, tokens: List[str]) -> int:
#         stack = []
#         for i in range(len(tokens)):
#             if self.isint(tokens[i]):
#                 stack.append(int(tokens[i]))
#             else:
#                 val2=stack.pop()
#                 val1=stack.pop()
#                 if tokens[i] =="+":
#                     stack.append(val1+val2)
#                 elif tokens[i] =="-":
#                     stack.append(val1-val2)
#                 elif tokens[i] =="*":
#                     stack.append(val1*val2)
#                 elif tokens[i] =="/":
#                     result = abs(val1) // abs(val2)
#                     if (val1 < 0) != (val2 < 0):
#                         result = -result
#         return stack[-1]
                    

#     def isint(self, char:str)->bool:
#         try:
#             int(char)
#             return True
#         except (ValueError, TypeError):
#             return False

import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if self.isint(tokens[i]):
                stack.append(int(tokens[i]))
            else:
                val2=stack.pop()
                val1=stack.pop()
                if tokens[i] =="+":
                    stack.append(val1+val2)
                elif tokens[i] =="-":
                    stack.append(val1-val2)
                elif tokens[i] =="*":
                    stack.append(val1*val2)
                elif tokens[i] =="/":
                    result = abs(val1) // abs(val2)
                    if (val1 < 0) != (val2 < 0):
                        result = -result
                    stack.append(result)
        return stack[-1]
                    

    def isint(self, char:str)->bool:
        try:
            int(char)
            return True
        except (ValueError, TypeError):
            return False




