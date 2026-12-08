class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        N = len(nums)
        seen = [False] * N
        for n in nums:
            if seen[n-1]:
                return n
            seen[n-1] = True