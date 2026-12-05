class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        if len(nums) == 1:
            return [nums[0]]
        maxVal = max(nums[0:k])
        out = [maxVal]

        l = 1
        r = k

        while r < len(nums):
            if nums[r] > maxVal:
                maxVal = nums[r]
            if nums[l-1] == maxVal:
                maxVal = max(nums[l:r+1])
            out.append(maxVal)
            l += 1
            r = l + k - 1
        
        return out
            



        