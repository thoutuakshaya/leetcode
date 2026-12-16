class Solution:
    def replaceDigits(self, s: str) -> str:
        stack=[]
        for i in s:
            if i.isalpha():
                stack.append(i)
            if i.isdigit():
                # letter=stack.pop()
                letter = stack[-1]
                k=chr(ord(letter) + int(i))
                stack.append(k)
        return "".join(stack)