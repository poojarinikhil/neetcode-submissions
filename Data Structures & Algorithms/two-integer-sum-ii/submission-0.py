class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        small_pointer=0
        large_pointer=len(numbers)-1
        while small_pointer!=large_pointer:
            if target<numbers[small_pointer]+numbers[large_pointer]:
                large_pointer-=1
            elif target>numbers[small_pointer]+numbers[large_pointer]:
                small_pointer+=1
            else:
                return[small_pointer+1,large_pointer+1]

        return[-1,-1]