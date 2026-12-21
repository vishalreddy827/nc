class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in groups:
                groups[key].append(word)
            else:
                groups.setdefault(key, [word]) 
        solution = []
        for item in groups.values():
            solution.append(item)
        return solution