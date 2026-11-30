class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        output = True
        list_str = list(s)
        for i in range(len(list_str)):
            if list_str[i] == "[" or list_str[i] == "(" or list_str[i] == "{" :
                stack.append(list_str[i])
            elif list_str[i] == "]" and stack and stack[-1] == "[":
                stack.pop()
            elif list_str[i] == ")" and stack and stack[-1] == "(":
                stack.pop()
            elif list_str[i] == "}" and stack and stack[-1] == "{":
                stack.pop()
            else:
                output = False
        if stack : 
            output = False
        return output            
        