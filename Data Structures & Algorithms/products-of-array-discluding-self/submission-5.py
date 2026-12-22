class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        counter = {}
        res = []
        for num in nums:
            counter[num] = counter.get(num,0) +1
        
        if counter.get(0, 0):
            if counter[0] > 1:
                return [0] * len(nums)
            else:  # exactly one zero
                product = 1
                for num in nums:
                    if num != 0:
                        product *= num
                res = [0] * len(nums)
                res[nums.index(0)] = product
                return res
        else:  # no zeros
            product = 1
            for num in nums:
                product *= num
            for num in nums:
                res.append(product // num)   # note: // not /
            return res

        return res

                
