class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        time = 0
        fresh = 0
        queue = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append([r,c])
        directions = [[0,1], [0, -1], [1,0], [-1,0]]
        while queue and fresh > 0:

            for i in range(len(queue)):
                row, col = queue.popleft()
                for dr, dc in directions:
                    adR , adC = dr + row, dc + col
                    if adR not in range(ROWS) or adC not in range(COLS) or grid[adR][adC] != 1:
                        continue
                    grid[adR][adC] = 2
                    queue.append([adR, adC])
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1

        