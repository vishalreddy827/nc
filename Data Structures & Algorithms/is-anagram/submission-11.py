class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        count_s = {} #n space
        count_t = {} #m space
        for char in s:
            count_s[char] = count_s.get(char, 0) + 1 #n time
        for char in t: #m time
            count_t[char] = count_t.get(char, 0) + 1
        return count_s == count_t