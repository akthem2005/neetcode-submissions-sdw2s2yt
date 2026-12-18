class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        seen = set()
        a=0
        m=0
        for x in nums:
            while x not in seen and x in s:
                while x-1 in s and x-1 not in seen:
                    x-=1
                seen.add(x)
                x+=1
                a+=1
            m = max(m, a)
            a=0

        return m