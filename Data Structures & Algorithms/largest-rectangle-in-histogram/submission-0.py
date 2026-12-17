class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        next_small = [len(heights)]*len(heights)
        prev_small = [-1]*len(heights)
        stack = []

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                l = stack.pop()
                next_small[l] = i
            stack.append(i)

        stack = []
        for i in range(len(heights)-1, -1, -1):
            while stack and heights[i] < heights[stack[-1]]:
                l = stack.pop()
                prev_small[l] = i
            stack.append(i)

        max_area = 0
        for i in range(len(heights)):
            max_area = max(max_area, heights[i] * (next_small[i] - prev_small[i] - 1))
        return max_area