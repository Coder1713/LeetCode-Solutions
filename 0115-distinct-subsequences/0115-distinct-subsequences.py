class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        memo = {}

        def solve(i: int, j: int) -> int:
            # Base case: matched all characters of t
            if j == n:
                return 1
            # Base case: ran out of characters in s before matching t
            if i == m:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            # Option 1: Skip the current character in s
            skip = solve(i + 1, j)
            
            # Option 2: Take (match) the current character if they are equal
            take = 0
            if s[i] == t[j]:
                take = solve(i + 1, j + 1)
                
            memo[(i, j)] = take + skip
            return memo[(i, j)]

        return solve(0, 0)  