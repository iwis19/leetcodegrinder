class Solution:
    def resultingString(self, s: str) -> str:

        """
        ultrafast optimization: stack + ascii offrip

        needed a slight hint mane

        544 ms runtime beats 60%
        """

        s = [ ord(char) for char in s ]
        stack = []

        for c in s:

            if not stack:
                stack.append(c)
                continue
            else:
                if abs(stack[-1] - c) in (1,25):
                    stack.pop()
                    continue
                else:
                    stack.append(c)

        return "".join([chr(asc) for asc in stack])
            
        
        



