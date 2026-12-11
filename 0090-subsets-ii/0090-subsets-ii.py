class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        occu = {}
        temp = []

        for x in nums:
            if x not in occu:
                temp.append(x)
            occu[x] = occu.get(x, 0) + 1

        r = []
        actu = []
        occu_acc = {}

        self.dp(temp, 0, occu, r, actu, occu_acc)
        return r

    def dp(self, nums, idx, occu_n, r, actu, occu_ac):
        r.append(list(actu))
        if idx >= len(nums):
            return

        dep = idx if ((nums[idx] not in occu_ac) or occu_ac[nums[idx]] < occu_n[nums[idx]]) else idx + 1
        for i in range(dep, len(nums)):
            actu.append(nums[i])
            if nums[i] in occu_ac:
                occu_ac[nums[i]] = occu_ac[nums[i]] + 1
            else:
                occu_ac[nums[i]] = 1
            self.dp(nums, i, occu_n, r, actu, occu_ac)
            g = actu.pop()
            occu_ac[g] = occu_ac[g] - 1
        