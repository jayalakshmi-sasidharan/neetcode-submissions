class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows = len(grid)
        cols = len(grid[0])
        visited = set()

        def bfs(r, c):
            nonlocal maxArea
            directions = [[1, 0], [0, 1], [-1,0], [0, -1]]
            visited.add((r,c))
            queue = deque()
            queue.append((r,c))
            area = 1
            while queue:
                r , c = queue.popleft()
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc

                    if row in range(rows) and col in range(cols) and (row,col) not in visited and grid[row][col] == 1:
                        area += 1
                        visited.add((row,col))
                        queue.append((row,col))
                maxArea = max(maxArea, area)


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    bfs(r, c)
        return maxArea

        