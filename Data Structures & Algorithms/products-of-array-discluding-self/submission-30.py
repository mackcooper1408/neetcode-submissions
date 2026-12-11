class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        all_product = 1
        zero_cnt = 0
        output = []

        for n in nums:
            if n == 0:
                zero_cnt += 1
            else:
                all_product *= n
        print(all_product)

        if zero_cnt > 1:
            return [0] * len(nums)
        
        for n in nums:
            if n == 0:
                output.append(all_product)
            elif zero_cnt == 1:
                output.append(0)
            else:
                output.append(int(all_product / n))
        
        return output
        
