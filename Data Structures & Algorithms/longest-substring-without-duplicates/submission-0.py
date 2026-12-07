class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int: 
        l=0
        max_length = 0
        s1 = set()
        for r in range(0,len(s)):
            while (s[r] in s1):
                s1.remove(s[l])
                l = l+1

            s1.add(s[r])
            length = r-l+1
            max_length = max(length,max_length)
            r = r+1
        return max_length