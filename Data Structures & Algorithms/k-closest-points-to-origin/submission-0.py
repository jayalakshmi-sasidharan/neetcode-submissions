class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        for x,y in points:
            dis = math.sqrt((x ** 2) + (y ** 2))  
            heapq.heappush(maxHeap, [-dis,x,y])
            if len(maxHeap) > k:
                heapq.heappop(maxHeap)
            
        return [[x,y] for dis, x, y in maxHeap]

            


        