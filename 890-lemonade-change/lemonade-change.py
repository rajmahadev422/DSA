class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        cost = [0]*3

        for bill in bills:
            if bill == 5:
                cost[0] += 1
            elif bill == 10 and cost[0] >= 1:
                cost[1] += 1
                cost[0] = cost[0] - 1
            elif bill == 20 and cost[0] >= 1 and cost[1] >= 1:
                cost[2] = cost[2] + 1
                cost[0] = cost[0] - 1
                cost[1] = cost[1] - 1
            elif bill == 20 and cost[0] >= 3:
                cost[2] = cost[2] + 1
                cost[0] = cost[0] - 3
            else:
                return False
        return True