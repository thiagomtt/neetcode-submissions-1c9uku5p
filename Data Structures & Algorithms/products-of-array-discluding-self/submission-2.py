class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_prefix = total_suffix = 1
        prefix_products = []
        suffix_products = []
        l, r = 0, len(nums)-1
        for n in range(len(nums)):
            total_prefix *= nums[l]
            total_suffix *= nums[r]
            prefix_products.append(total_prefix)
            suffix_products.append(total_suffix)
            l+=1
            r-=1
        suffix_products.reverse()
        
        res = []
        for i in range(len(nums)):
            product_left = prefix_products[i-1] if i > 0 else 1
            product_right = suffix_products[i+1] if i < len(nums)-1 else 1
            res.append(product_left * product_right)
        
        return res