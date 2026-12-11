class Solution:
    # def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #     counter = defaultdict(int)

    #     for n in nums:
    #         counter[n] += 1

    #     srt_counter = sorted(counter, key=counter.get)
    #     print(srt_counter)
    #     return srt_counter[-k:]

    #     # O(nlogn)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)

        for n in nums:
            counter[n] += 1

        heap = []
        for num in counter.keys():
            heapq.heappush_max(heap, (counter[num], num))

        res = []
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])

        return res