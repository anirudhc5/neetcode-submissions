class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1: return 1
        if n == 2: return 2
        steps = [1,2]
        for i in range(2, n):
            steps.append(steps[-1] + steps[-2])
        return steps[n-1]
        