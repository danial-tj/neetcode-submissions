class Solution:
    def isValid(self, s: str) -> bool:
        paranthesis = {'[':']', '{':'}', '(':')'}
        stack = []
        if len(s) %2 !=0:
            return False

        for c in s:
            if c in paranthesis.keys():
                stack.append(c)
            
            else:

                if not stack or paranthesis[stack[-1]] != c:
                    return False
                
                stack.pop()
            

        return not stack

        
        