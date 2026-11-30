class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if (i == '(' or i=='{' or i=='['):
                stack.append(i)
            else:
                if(len(stack)==0):
                    return False
                ch = stack[-1]
                if((i==')' and ch=='(') or (i==']' and ch=='[') or (i=='}' and ch=='{')):
                    stack.pop()
                    continue
                else:
                    return False
        return len(stack)==0

                
        