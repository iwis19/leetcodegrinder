class Solution:
    def minOperations(self, nums: list[int]) -> int:

        """
        need TO LEARN and practice union find

        326 ms beats 72%
        """

        parent = {x: x for x in nums}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        n = len(nums)
        res = 0

        for i in range(n//2):
            l, r = find(nums[i]), find(nums[-1-i])

            if l != r:
                parent[l] = r
                res += 1

        return res
