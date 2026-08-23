class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        res = right

        def canShip(cap):
            ship,currCap = 1, cap

            for w in weights:
                if currCap - w < 0:
                    ship += 1
                    currCap = cap
                currCap -= w
            return ship <= days

        while left <= right:
            mid = (left + right) // 2
            if canShip(mid):
                res = min(res, mid)
                right = mid - 1

            else:
                left = mid + 1
        return res

        