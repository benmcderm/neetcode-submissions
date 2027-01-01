class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mymap = {}
        
        for index, item in enumerate(nums):
            if target - item in mymap:
                return [mymap.get(target - item), index]
            
            mymap[item] = index