class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        group = {}
        for w in strs:
            key = "".join(sorted(w))
            if key in group:
                group[key].append(w)
            else:
                group[key] = [w]
        result = [words for words in group.values()]
        return result