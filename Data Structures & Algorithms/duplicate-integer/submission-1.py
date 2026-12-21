class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        no_dupes = set(nums)
        if(len(nums) == len(no_dupes)):
            return False
        else:
            return True

        #unoptimized
        #for i, num in enumerate(nums):
         #   if num in seen:
          #      return True
           # else:
            #    seen[num] = i
        #return False