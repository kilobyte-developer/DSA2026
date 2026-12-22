class Solution(object):
    def threeSum(self, nums):
        return list({(a, -a - b, b) for s in [sorted(nums)] for i, a in enumerate(s) if not (i > 0 and a == s[i - 1]) for seen in [set()] for b in s[i + 1:] if (-a - b in seen) or seen.add(b)})
