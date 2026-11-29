class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        maxArea = 0
        stack = []

        #stack.append([0, heights[0]])
        for i in range(len(heights)):
            start = i
            while stack and heights[i] < stack[-1][1]:
                maxArea = max(maxArea, stack[-1][1] * (i - (stack[-1][0])))
                start = stack[-1][0]
                stack.pop()
            stack.append([start , heights[i]])

        for i , h in stack:
            maxArea = max(maxArea, h  * (len(heights) - i))
 
        return maxArea