class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i,j = 0,1
        while j < len(nums):
            if nums[i]<nums[j]:
                i+=1
                nums[i] = nums[j]
            j+=1
        return i+1

if __name__ == "__main__":
    solution = Solution()
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    new_nums = solution.removeDuplicates(nums=nums)
