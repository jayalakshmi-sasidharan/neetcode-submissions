class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            mid = (l + r)// 2

            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
            
        pivot = l

        def binary_search(left, right):
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

        result = binary_search(0, pivot - 1)
        if result != -1:
            return result
        return binary_search(pivot, len(nums) - 1)

        # left = 0
        # right = len(nums) - 1
        # while left <= right:
        #     mid = (left + right) // 2
        #     if nums[pivot] <= target <= nums[right]:
        #         left = pivot
        #     elif nums[left] <= target < nums[pivot]:
        #         right = pivot - 1
        #     else:
        #         return mid

        # return -1
            
        