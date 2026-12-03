class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        cnt = 0
        if len(nums) == 1:
            return 1
        for i in range (1, len(nums)-1):
            if nums[i] >= (nums[i-1] + nums[i+1])/2:
                cnt += 1
        if nums[-1] >= nums[-2]:
            cnt += 1
        if nums[0] >= nums[1]:
            cnt += 1
        return cnt