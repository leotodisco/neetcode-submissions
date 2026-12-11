class Solution:
    def isPal(self, s: str) -> bool:
        i, j = 0, len(s)-1
        while i<j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
        return True

    def validPalindrome(self, s: str) -> bool:
        cleanedStr = "".join([ch.lower() for ch in s if ch.isalnum()] )
        l, r = 0, len(cleanedStr)-1
        while l < r:
            if cleanedStr[l] != cleanedStr[r]:
                return self.isPal(s[l+1:r+1]) or self.isPal(s[l:r])
            l+=1
            r-=1
        return True
