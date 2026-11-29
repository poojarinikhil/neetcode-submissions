class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for i in range(len(nums)):
            if nums[i] not in frequency:
                frequency[nums[i]] = 0
            frequency[nums[i]]+=1

        sorted_by_value = dict(sorted(frequency.items(), key= lambda item:item[1], reverse = True))
        output = list(sorted_by_value)[:k]
        return output

