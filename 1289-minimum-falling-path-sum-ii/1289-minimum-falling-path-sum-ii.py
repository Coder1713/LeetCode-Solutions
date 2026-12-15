
class Solution:
    def minFallingPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid)

        dp = [[0] * n for _ in range(n)]

        # Base case: last row
        for c in range(n):
            dp[n-1][c] = grid[n-1][c]

        # Move from second-last row to first row
        for r in range(n-2, -1, -1):

            first_min = float('inf')
            second_min = float('inf')
            first_index = -1

            # Find smallest and second-smallest
            # values in the next row
            for j in range(n):
                val = dp[r+1][j]

                if val < first_min:
                    second_min = first_min
                    first_min = val
                    first_index = j

                elif val < second_min:
                    second_min = val

            # Calculate current row
            for c in range(n):
                if c == first_index:
                    dp[r][c] = grid[r][c] + second_min
                else:
                    dp[r][c] = grid[r][c] + first_min

        return min(dp[0])
