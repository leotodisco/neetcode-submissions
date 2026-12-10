class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        right, left = len(s)-1, 0
        while left <= right:
            s[right], s[left] = s[left], s[right]
            left+=1
            right-=1

        return 