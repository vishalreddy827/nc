class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       # if len(s) != len(t):
        #    return False
        #look at the end for a shortcut
        #maintain counter of the seen characters in the HashMap
        
    #    hashS, hashT = {}, {}
   #     for i in range(len(s)):
    #        hashS[s[i]] = 1 + hashS.get(s[i], 0)
     #       hashT[t[i]] = 1 + hashT.get(t[i], 0)
    #    return hashS == hashT
        
        # shortcut 1
        # return Counter(s) == Counter(t)

        #shortcut 2 
        return sorted(s) == sorted(t)