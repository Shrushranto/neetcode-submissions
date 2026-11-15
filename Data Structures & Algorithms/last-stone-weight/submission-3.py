import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxH = [-wt for wt in stones]
        heapq.heapify(maxH)

        while len(maxH) > 1:
            first = -heapq.heappop(maxH)
            second = -heapq.heappop(maxH)

            if first == second:
                continue
            else:
                second = first - second
                heapq.heappush(maxH, -second)
        
        return -maxH[0] if maxH else 0