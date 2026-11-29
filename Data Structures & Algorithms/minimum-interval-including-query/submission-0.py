
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:

        # Step 1: Sort intervals by starting point
        intervals.sort()

        # Step 2: Sort queries with their original indices
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))

        # Step 3: Create min heap and result array
        minHeap = []
        result = [-1] * len(queries)

        i = 0

        # Step 4: Process queries in sorted order
        for q, index in sorted_queries:

            # Step 5: Add all intervals starting before or at query
            while i < len(intervals) and intervals[i][0] <= q:
                left, right = intervals[i]

                # Heap stores interval length and ending point
                heapq.heappush(minHeap, (right - left + 1, right))
                i += 1

            # Step 6: Remove intervals that end before query
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)

            # Step 7: Get the smallest valid interval
            if minHeap:
                result[index] = minHeap[0][0]

        return result
