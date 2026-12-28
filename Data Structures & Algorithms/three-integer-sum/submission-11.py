class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i, num in enumerate(nums):
            if num > 0:
                break
            if i > 0 and num == nums[i-1]:
                continue

            l,r = i+1, len(nums)-1
            
            while l < r:
                summation = num + nums[l] + nums[r]
                if summation > 0:
                    r -= 1
                elif summation < 0:
                    l += 1
                else:
                    #we have found a match then we need to
                    #update the left pointer until we get a new number
                    res.append([num,nums[l],nums[r]])
                    l +=1
                    r -=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    

        return res


        