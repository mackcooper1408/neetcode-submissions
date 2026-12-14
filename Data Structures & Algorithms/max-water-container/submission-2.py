class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # naive O(n^2)
        max_area = 0
        # for i, h in enumerate(heights):
        #     j = i + 1
        #     while j < len(heights):
        #         width = j - i
        #         height = min(h, heights[j])
        #         area = width * height
        #         max_area = max(max_area, area)
        #         j += 1

        l, r = 0, len(heights) - 1
        while l < r:
            width = r - l
            height = min(heights[l], heights[r])
            area = width * height
            max_area = max(max_area, area)
            if heights[r] <= heights[l]:
                r -= 1
            else:
                l += 1

        return max_area
        