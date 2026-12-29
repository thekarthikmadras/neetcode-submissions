class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # To Do
        # default dict with freq as key and n as values
        # return top k ns
        freq = defaultdict()
        for n in nums:
            freq[n] = 1 + freq.get(n, 0)
        sorted_dict = dict(sorted(freq.items(), key = lambda item:item[1], reverse = True))
        return list(sorted_dict)[:k]