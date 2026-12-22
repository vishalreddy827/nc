class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums)+1)]
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        for i, key in enumerate(count.keys()):
            bucket[count.get(key)].append(key)

        result = []

        for lst in reversed(bucket):
            for i in lst:
                result.append(i)
                if(len(result)==k):
                    return result