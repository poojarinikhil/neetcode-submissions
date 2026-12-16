import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s=re.sub(r'[^a-zA-Z0-9]', '', s)
        chars = list(clean_s.replace(" ","").lower())
        for i in range(len(chars)//2):
            j=len(chars)-i-1
            if chars[i]!=chars[j]:
                return False
        return True
