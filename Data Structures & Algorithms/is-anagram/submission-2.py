class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #maintain counter of the seen characters in the HashMap
        if(len(s) != len(t)):
            return False
        seen = {}
        for index, char in enumerate(s):
            if char not in seen:   
                seen[char] = 1
            else:
                seen[char] += 1

        for char in t:
            if char not in seen or seen[char] == 0:
                return False
            else:
                seen[char] -= 1
        return True