class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums :
            return []
        seen = {}
        for idx, v in enumerate(nums):
            candidate = target - v
            if candidate in seen:
                return [seen[candidate], idx]
            seen[v] = idx
        print(f"{seen}")
        return []
        