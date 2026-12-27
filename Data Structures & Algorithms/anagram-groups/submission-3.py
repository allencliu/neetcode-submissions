class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            countS = [0] * 26 
            for c in s:
                countS[ord('a') - ord(c)] += 1
            res[tuple(countS)].append(s)
        
        return list(res.values())