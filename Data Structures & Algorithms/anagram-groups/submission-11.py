class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ''' result = defaultdict(list)
        for w in strs:
            key = "".join(sorted(w))
            result[key].append(w)
        return list(result.values()) '''
        result = defaultdict(list)
        for w in strs:
            count = [0] * 26
            for c in w:
                count[ord(c) - ord('a')] += 1
            result[tuple(count)].append(w)
        return list(result.values())