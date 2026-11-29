class Solution:
    def findMirrorException(self, nums: list[int]) -> int:

        s = set(nums)
        seen = set()

        """
        reverse a number:

        19 -> 91

        go backwards, 9, 90+1, etc
        """
        
        for num in nums:
            if num not in seen:
                temp = num
                reversed = 0

                while num:
                    dig = num % 10
                    reversed = reversed * 10 + dig
                    num //= 10

                if reversed not in s:
                    return temp

                seen.add(temp)

        return -1
            
