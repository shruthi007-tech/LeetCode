class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for ch in tokens:
            c=['+','-','/','*']
            if ch not in c :
                stack.append(int(ch))
            else:
                b=stack.pop()
                a=stack.pop()
                if ch=='+':
                    res=a+b
                    stack.append(res)
                elif ch=='-':
                    res=a-b
                    stack.append(res)
                elif ch=='*':
                    res=a*b
                    stack.append(res)
                else:
                    res=int(a/b)
                    stack.append(res)
        return stack[-1]
        