class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.mergesort(nums)

   
    def mergesort(self, nums):
        if len(nums) <= 1:
            return nums

       
        mid = len(nums) // 2

        left_half = self.mergesort(nums[:mid])
        right_half = self.mergesort(nums[mid:])

        return self.merge(left_half, right_half)

    
    def merge(self, l, r):
        sorted_list = []
        i = 0
        j = 0

        while i < len(l) and j < len(r):

            if l[i] <= r[j]:
                sorted_list.append(l[i])
                i += 1
            else:
                sorted_list.append(r[j])
                j += 1

        while i < len(l):
            sorted_list.append(l[i])
            i += 1

        while j < len(r):
           
            sorted_list.append(r[j])
            j += 1

        return sorted_list
