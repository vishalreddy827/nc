class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #ok we got the count, what next?
        #we have to return the n elements with the highest count
        #like 2 elements in the list which have the highest count
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        #well idk if i could've solved this but i learnt how to sort
        #dictionaries using the values (also works if you pass keys btw)
        final_list =  list(dict(sorted(count.items(), key = lambda item: item[1], reverse = True)))
        return final_list[:k]