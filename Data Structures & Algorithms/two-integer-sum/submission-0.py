class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_track = defaultdict(list)
        for i in range(len(nums)):
            dict_track[nums[i]].append(i)
        
        for j in range(len(nums)):
            num = target - nums[j]
            if num in dict_track:
                for idx in dict_track[num]:
                    if idx != j:
                        return [j, idx]