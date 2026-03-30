# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        
        median = len(pairs)//2

        first_half_merged = self.mergeSort(pairs[:median])
        second_half_merged = self.mergeSort(pairs[median:])

        output = self.merge(first_half_merged, second_half_merged, median)

        return output


    def merge(self, first_half_merged, second_half_merged, median) -> List[Pair]:
        merged = []
        first_pointer = second_pointer = 0

        while first_pointer < len(first_half_merged) and second_pointer < len(second_half_merged):
            if first_half_merged[first_pointer].key <= second_half_merged[second_pointer].key:
                merged.append(first_half_merged[first_pointer])
                first_pointer += 1
            else:
                merged.append(second_half_merged[second_pointer])
                second_pointer += 1
        
        merged.extend(first_half_merged[first_pointer:])
        merged.extend(second_half_merged[second_pointer:])            
        
        return merged
