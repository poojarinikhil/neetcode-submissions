class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        stack = []
        for i in range(0,len(temperatures)):
            if not stack:
                stack.append(i)
            elif stack and temperatures[i]<temperatures[stack[-1]]:
                stack.append(i)
            else:
                while stack and temperatures[i]>temperatures[stack[-1]]:
                    if stack :
                        pos = stack.pop()
                        val = i - pos
                        result[pos] = val
                stack.append(i)
                    
        return result