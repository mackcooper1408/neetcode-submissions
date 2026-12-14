class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # []
        # 
        # [-1,0,1,2,-1,-4]

        # [[-4, -3, 7], [-3, -2, 5], [-2, 0, 2], [-1, -1, 2]]
        #                   i  j     k   
        # [-4, -3, -2, -1, -1, 0, 1, 2, 5, 7]
        sorted_nums = sorted(nums)
        
        output = set()
        for i, num in enumerate(sorted_nums):
            if num > 0:
                break

            j = i + 1
            k = len(nums) - 1
            while j < k:
                three_sum = sorted_nums[i] + sorted_nums[j] + sorted_nums[k]
                if three_sum == 0:
                    output.add((sorted_nums[i], sorted_nums[j], sorted_nums[k]))
                    j += 1
                    k -= 1
                if three_sum < 0:
                    j += 1
                if three_sum > 0:
                    k -= 1
        
        return [list(t) for t in output]
            

        