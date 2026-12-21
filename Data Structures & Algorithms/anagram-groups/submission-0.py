class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a dictionary
        # keys   - words in sorted order
        # values - list of the words from input (that are anagrams of the key)
        # that's my idea for now
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            groups.setdefault(key, []).append(word)
        output = []
        for lst in groups.values():
            output.append(lst)
        return output
