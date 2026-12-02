class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A = nums1
        B = nums2
        total = len(nums1) + len(nums2)
        half = total // 2
        if len(A) > len(B):
           A, B = B, A
        
        l = 0
        r = len(A) - 1
        while True:
            mid = (l + r) // 2
            j = half - mid - 2

            Aleft = A[mid] if mid >= 0 else float("-inf")
            Aright = A[mid + 1] if mid + 1 < len(A) else float("inf")
            Bleft = B[j] if j >= 0 else float("-inf")
            Bright = B[j + 1] if j + 1 < len(B) else float("inf")

            if Aleft <= Bright and Aright >= Bleft:
                if total % 2:
                    return min(Aright, Bright)
                else:
                    return (max(Aleft, Bleft) + min (Aright, Bright)) / 2
            elif Aleft > Bright:
                r = mid - 1
            elif Bleft > Aright:
                l = mid + 1



            


        