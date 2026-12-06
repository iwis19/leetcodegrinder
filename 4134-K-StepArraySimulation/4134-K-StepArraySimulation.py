class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:

        """
        124 ms runtime beats 96%
        """

        n = len(nums)

        for _ in range(k):

            updated = nums[:]

            for i in range(n):
    
                if i and nums[i] > nums[i-1]:
                    updated[i] += 1
                if i<n-1 and nums[i] <= nums[i+1]:
                    updated[i] -= 1
    
            nums = updated

        return nums
