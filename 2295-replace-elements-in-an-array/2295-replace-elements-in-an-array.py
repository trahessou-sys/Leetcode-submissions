class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        map={}
        for i in range(len(nums)):
            map[nums[i]]=i
        for i in range(len(operations)):
            idx=map[operations[i][0]]
            del map[operations[i][0]]
            nums[idx]=operations[i][1]
            map[operations[i][1]]=idx
        return nums
        