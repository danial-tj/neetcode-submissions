class Solution:
    def trap(self, height: List[int]) -> int:
        #we start at x so we keeo going until we hit a bar higher
        #or equal that's where we stop and need to calculate 
        #the trapped water so the boundaries are the starting point
        #and the end point where height is higher or equal to starting
        #point. we store these somewhere and at the end we just sum the
        #up?

        #optimal solution is O(n) runtime and O(n) space
        #we need the space prob for the amount of the water
        #at each index

        res = 0

        n = len(height)
        left_max = [0] * n
        right_max = [0] * n

        running = 0

        for i in range(n):
            running = max(running, height[i])
            left_max[i] = running

        running = 0
        for i in range(n-1,-1,-1):
            running = max(running, height[i])
            right_max[i] = running
            


        for i in range(len(height)):
            water_at_i = min(left_max[i], right_max[i]) - height[i]
            if water_at_i > 0:
                res += water_at_i

        return res



            
        