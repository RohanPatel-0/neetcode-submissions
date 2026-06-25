import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        if k > len(nums):
            return nums
        
        freqs = {}
        for i in nums:
            if freqs.get(i) is None:
                freqs[i] = 1
            else:
                freqs[i] += 1
        heap = []
        for i, j in freqs.items():
            heapq.heappush(heap, (j, i))
        res = heapq.nlargest(k, heap)

        final = []
        for i, j in res:
            final.append(j)
        return final
        
