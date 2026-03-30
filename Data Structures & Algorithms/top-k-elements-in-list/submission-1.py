class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        appear_times = defaultdict(int)

        for num in nums:
            appear_times[num] += 1
        
        # Sort elements by frequency in descending order and take the top k
        sorted_elements = sorted(appear_times.keys(), key=lambda x: appear_times[x], reverse=True)
        most_frequent_elements = sorted_elements[:k]

        return most_frequent_elements