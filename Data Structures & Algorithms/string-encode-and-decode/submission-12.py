class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = []
        while i<len(s):
            j = i
            while s[j] != "#":
                j+=1
            size = int(s[i:j])
            i = j+1
            temp = []
            decoded.append(s[i:i+size])
            i+=size
        return decoded