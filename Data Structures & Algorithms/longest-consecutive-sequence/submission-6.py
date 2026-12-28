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
            length = 1
            while n + length in numset:
                length += 1
            result = max(result, length)

        return result
        