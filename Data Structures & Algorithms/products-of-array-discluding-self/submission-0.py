class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        product = 1
        product_without_zero = 1

        for num in nums:
            if num != 0:
                product_without_zero *= num
            else:
                zero_count += 1
            product *= num

        if zero_count > 1:
            return [0] * len(nums)

        return [int(product / nums[i]) if nums[i] != 0 else product_without_zero for i in range(len(nums))]