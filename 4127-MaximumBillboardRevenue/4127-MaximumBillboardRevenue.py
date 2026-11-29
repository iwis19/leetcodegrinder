class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:

        """
        pick the city that is the most far away from other cities?

        but idt that would work because revenue is also something to be considered

        variables here:
        - position
        - revenue at each city
        - etc
        """

        n = len(positions)

        left, right = [0] * (n+1), [0] * (n+1)

        j = 0

        for i in range(n):
            while j < i and positions[i] - positions[j] >= gap:
                j += 1

            left[i+1] = max(left[i], left[j] + revenue[i])

        j = n-1

        for i in range(n-1, -1, -1):
            while j > i and positions[j] - positions[i] >= gap:
                j -= 1

            right[i] = max(right[i+1], right[j+1] + revenue[i])

        res = left[n]
        l = r = 0

        for i in range(n):
            while l < i and positions[i] - positions[l] >= 2*gap:
                l += 1

            while r < n and positions[r] - positions[i] < 2*gap:
                r += 1

            res = max(res, left[l] + right[r] + boost * revenue[i])

        return res
