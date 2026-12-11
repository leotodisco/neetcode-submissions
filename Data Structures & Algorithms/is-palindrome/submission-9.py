class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanedStr = "".join([ch.lower() for ch in s if ch.isalnum()] )
        i, j = 0, len(cleanedStr)-1
        while i<=j:
            if cleanedStr[i] != cleanedStr[j]:
                return False
            i+=1
            j-=1
    
        return True
