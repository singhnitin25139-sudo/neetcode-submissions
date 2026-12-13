
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        # Step 1: Get dimensions of matrix
        ROWS = len(matrix)
        COLS = len(matrix[0])

        # Step 2: Initialize DP matrix
        dp = {}

        # Step 3: Define DFS function
        def dfs(r, c):

            # If already calculated, return stored result
            if (r, c) in dp:
                return dp[(r, c)]

            # Current cell itself forms a path of length 1
            dp[(r, c)] = 1

            # Four possible directions
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            # Step 4: Explore neighboring cells
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                # Check boundaries and strictly increasing condition
                if (0 <= nr < ROWS and
                    0 <= nc < COLS and
                    matrix[nr][nc] > matrix[r][c]):

                    dp[(r, c)] = max(
                        dp[(r, c)],
                        1 + dfs(nr, nc)
                    )

            return dp[(r, c)]

        # Step 5: Check every cell
        result = 0

        for r in range(ROWS):
            for c in range(COLS):
                result = max(result, dfs(r, c))

        return result
