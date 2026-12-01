class Solution:
    def numIslands(self, grid):
        if not grid or not grid[0]:
            return 0
            
        #Initialize vraible
        rows = len(grid)
        cols = len(grid[0])
        islands = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        #Scan every cell in the grid
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue

                # Each unvisited land cell starts a new island. Initialize BFS
                islands += 1
                queue = deque([(r, c)])
                grid[r][c] = "0"

                # Using BFS to serach all the island
                while queue:
                    x, y = queue.popleft()

                    for dx, dy in directions:
                        nx = x + dx
                        ny = y + dy
                        
                        # Check boundaries and unvisited land
                        if (
                            0 <= nx < rows
                            and 0 <= ny < cols
                            and grid[nx][ny] == "1"
                        ):
                            # Mark as visited and add to the queue
                            grid[nx][ny] = "0"
                            queue.append((nx, ny))
                            
        # Return the total number of islands
        return islands


##The time complexity is O(m times n), because each cell is processed at most once.
##The worst-case space complexity is O(m times n) because of the BFS queue.




