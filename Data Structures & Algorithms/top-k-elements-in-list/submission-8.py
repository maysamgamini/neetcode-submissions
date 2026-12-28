class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        max_hp = [(-f, n) for n, f in freq.items()]
        heapq.heapify(max_hp)
        
        result = []
        for _ in range(k):
            result.append(heapq.heappop(max_hp)[1])
        return result