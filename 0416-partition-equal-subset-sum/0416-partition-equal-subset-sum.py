class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target, rmdr = divmod(sum(nums), 2)
        if rmdr:
            return False
        dp = [True] + [False] * target
        for num in nums:
            for curr in range(target, num - 1, -1):
                dp[curr] |= dp[curr - num]
        return dp[target]
        