class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        currSum = 0
        preMap = {0:1}

        for num in nums:
            currSum += num
            diff = currSum - k

            result += preMap.get(diff,0)
            preMap[currSum] = 1 + preMap.get(currSum,0)

        return result

