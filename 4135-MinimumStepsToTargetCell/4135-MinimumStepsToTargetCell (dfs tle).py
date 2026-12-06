class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:

        """
        backtracking hour

        THIS PROBLEM IS SO WIERRD I NEED TO FIDN ENTRY POINTS TOO WTF

        mane even with pruning i had to give ts up fugg
        """

        rows, cols = len(grid), len(grid[0])

        starts = set()

        # currently im on top + bottom row lf top openings + bottom openings
        for c in range(cols):
            if grid[0][c] & 1:
                starts.add((0,c))
            if (grid[rows-1][c] >> 2) & 1:
                starts.add((rows-1, c))

        # lf left row, left openings + right row, right openings
        for r in range(rows):
            if (grid[r][0] >> 3) & 1:
                starts.add((r,0))
            if (grid[r][cols-1] >> 1) & 1:
                starts.add((r, cols-1))

        if not starts:
            return -1

        d = {
            0: (0, -1),
            1: (1, 0),
            2: (0, 1),
            3: (-1, 0)
        }

        res = math.inf
        goal = (target[0], target[1])
        dist = {}

        def dfs(been, r, c, steps):
            nonlocal res

            steps += 1

            if steps >= res:
                return

            if steps >= dist.get((r, c), math.inf):
                return

            dist[(r, c)] = steps
            
            if (r,c) == goal:
                #print(been)
                res = min(res, steps)
                return

            been.add((r,c))

            # find open directions from here
            for i in range(4):
                #print(r,c,grid[r][c],(grid[r][c] >> i) & 1)
                if not (grid[r][c] >> i) & 1:
                    continue
                    
                n_r, n_c = r + d[i][1], c + d[i][0]
                
                if not (n_r, n_c) in been and 0 <= n_r < rows and 0 <= n_c < cols:
                    been.add((n_r, n_c))
                    dfs(been, n_r, n_c, steps)
                    been.remove((n_r, n_c))

        for r,c in starts:
            dfs(set(), r, c, 0)

        return res if res != math.inf else -1
        ©leetcode
