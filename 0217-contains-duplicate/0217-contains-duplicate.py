class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # for i in nums:
        #     if nums.count(i)>1:
        #         return True
        # return False
        dupli=set()
        for i in nums:
            if i in dupli:
                return True
            else:
                dupli.add(i)
        return False