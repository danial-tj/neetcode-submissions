class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for i,n in enumerate(nums):
            counter[n] = counter.get(n,0) +1

        holder = [[] for _ in range(len(nums) + 1)]
        for key,value in counter.items():
            holder[value].append(key)
        
        i = len(holder) - 1        # last valid index
        res = []
        while i >= 0 and len(res) < k:
            for n in holder[i]:
                res.append(n)
                if len(res) == k:
                    break
            i -= 1
        return res


        res