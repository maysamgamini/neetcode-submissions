class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        numset = set(nums)
        result = 0
        for n in numset:
            if n - 1 in numset:
                continue
            #possible solution
            candidate = 1
            while n + 1 in numset:
                candidate += 1
                n = n + 1
            result = max(result, candidate)

        return result
        