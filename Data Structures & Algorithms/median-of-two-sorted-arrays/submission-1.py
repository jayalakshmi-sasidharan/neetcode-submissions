class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        newNum = (nums1 + nums2)
        newNum.sort()
        size = len(newNum)
        mid = (0 + (size - 1)) // 2
        if size %  2 == 0:
            return (newNum[mid] + newNum[mid + 1]) / 2
        else:
            return newNum[mid]

