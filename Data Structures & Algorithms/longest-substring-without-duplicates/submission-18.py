class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        best = 0
        curr = 0
        left = 0
        for right, v in enumerate(s):
            while v in seen:
                seen.remove(s[left])
                left += 1
            seen.add(v)
            curr = right - left + 1
            if curr > best:
                best = curr
        return best