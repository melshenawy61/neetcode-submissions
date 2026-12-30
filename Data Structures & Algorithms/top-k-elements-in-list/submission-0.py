class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicts ={}
        for num in nums:
            dicts[num] = dicts.get(num, 0) + 1
        sorted_dict = dict(sorted(dicts.items(), key=lambda x: x[1], reverse=True))

        return list(sorted_dict.keys())[:k]
