class Solution:
    def climbStairs(self, n: int) -> int:
        combinations = [0,1,2]
        for i in range(3, n+1):
            combinations.append(combinations[i-1] + combinations[i-2])
        
        print(f"{combinations}")
        return combinations[n]
