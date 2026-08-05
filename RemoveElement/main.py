class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        p1 = 0

        if not nums:
            return 0    

        while True:
            if p1 == (len(nums) - 1):
                if nums[p1] == val:
                    nums.pop(p1)
                break

            elif nums[p1] == val:
                nums.pop(p1)
                continue

            p1 += 1

        return len(nums)


solution = Solution()
mylist = [4,4,0,1,0,2]
val = 0
new_list = solution.removeElement(nums=mylist, val=val)
print(new_list)