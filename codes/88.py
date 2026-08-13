class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Pointers for nums1, nums2, and placement index in nums1
        p1 = m - 1
        p2 = n - 1
        wp = m + n - 1

        # Work backwards through both arrays
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[wp] = nums1[p1]
                p1 -= 1
            else:
                nums1[wp] = nums2[p2]
                p2 -= 1
            wp -= 1

        # If there are remaining elements in nums2, copy them over
        # (If p1 >= 0, those elements are already in place inside nums1)
        while p2 >= 0:
            nums1[wp] = nums2[p2]
            p2 -= 1
            wp -= 1