class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        buckets = [[] for i in range(len(nums) + 1)]
        final_list = []
        for element, frequency in count.items():
                buckets[frequency].append(element)
        for val in reversed(buckets):
            if val: # makes sure the specific bucket being checked is not empty
                for item in val:
                    final_list.append(item)
                    if len(final_list) == k:
                        return final_list