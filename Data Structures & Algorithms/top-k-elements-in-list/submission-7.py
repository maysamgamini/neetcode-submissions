class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        freq = {}
        for n in nums:
            freq[n] = freq.get(n,0) + 1
        min_hp = []
        for n,f in freq.items():
            min_hp.append((-f,n))
        heapq.heapify(min_hp)
        for i in range(k):
            result.append(heapq.heappop(min_hp)[1])
        return result
        