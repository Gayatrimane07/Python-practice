# Longest substring without repeating characters
s = "abcabcbb"
seen = {}
left = 0
ans = 0
for right in range(len(s)):
    ch = s[right]
    if ch in seen and seen[ch] >= left:
        left = seen[ch] + 1
    seen[ch] = right
    ans = max(ans, right - left + 1)
print(ans)

# First and last occurrence in sorted array
from bisect import bisect_left, bisect_right
arr = [1, 2, 2, 2, 3, 4]
target = 2
print([bisect_left(arr, target), bisect_right(arr, target) - 1])
