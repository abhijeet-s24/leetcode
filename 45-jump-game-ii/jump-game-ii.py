class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        x=0
        left,right=0,0
        while right<n-1:
            farthest=0
            for i in range(left,right+1):
                farthest=max(nums[i]+i,farthest)
            left=right+1
            right=farthest
            x+=1
        return x