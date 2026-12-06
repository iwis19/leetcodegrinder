class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:

        """
        backtracking hour

        THIS PROBLEM IS SO WIERRD I NEED TO FIDN ENTRY POINTS TOO WTF
        """

        rows, cols = len(grid), len(grid[0])

        s = set()

        # currently im on top + bottom row lf top openings + bottom openings
        for c in range(cols):
            if grid[0][c] & 1:
                s.add((0,c))
            if (grid[rows-1][c] >> 2) & 1:
                s.add((rows-1, c))

        # lf left row, left openings + right row, right openings
        for r in range(rows):
            if (grid[r][0] >> 3) & 1:
                s.add((r,0))
            if (grid[r][cols-1] >> 1) & 1:
                s.add((r, cols-1))

        if not s:
            return -1

        d = {
            0: (0, -1),
            1: (1, 0),
            2: (0, 1),
            3: (-1, 0)
        }

        goal = tuple(target)
        been = set()
        q = deque()

        for r,c in s:
            q.append((r,c,1))

        while q:

            r,c,steps = q.popleft()

            if (r,c) == goal:
                return steps

            for i in range(4):
                if not (grid[r][c] >> i) & 1:
                    continue
        
                n_r, n_c = r + d[i][1], c + d[i][0]
        
                if 0 <= n_r < rows and 0 <= n_c < cols and (n_r, n_c) not in been:
                    been.add((n_r, n_c))
                    q.append((n_r, n_c, steps + 1))
                        
        return -1
        
