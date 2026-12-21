class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            groups.setdefault(key, []).append(word)
        output = []
        for lst in groups.values():
            output.append(lst)
        return output
        # this is my approach
        # review the video and re-solve once again
        # i dont think this method is very intuitive lol
        # it's way too simple
        # idk if it will be accepted in interviews