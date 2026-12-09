class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmS = {}
        for char in s:
            if char in hmS:
                hmS[char]+=1
            else:
                hmS[char]=1
        
        hmT = {}
        for char in t:
            if char in hmT:
                hmT[char]+=1
            else:
                hmT[char]=1
        
        for k, v in hmS.items():
            if k not in hmT or v != hmT[k]:
                return False

        for k, v in hmT.items():
            if k not in hmS or v != hmS[k]:
                return False

        return True

