class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        
        cnt = {}
        for n in nums:
            cnt[n] = cnt.get(n,0)+1
        
        res = 1
        for i in range(len(nums)):
            if nums[i]-1 not in cnt:
                v = nums[i]+1
                tmp = 1
                while v in cnt:
                    v+=1
                    tmp += 1
                res = max(res, tmp)
        
        return res

