class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:
        heap=[]
        maxreach=startFuel
        stops=0
        for position,fuel in stations+[[target,0]]:
            while maxreach<position:
                if not heap:
                    return -1
                maxreach+=-heapq.heappop(heap)
                stops+=1
            heapq.heappush(heap,-fuel)
        return stops