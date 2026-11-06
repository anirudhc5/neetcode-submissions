class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        queue = deque([])
        ones = 0
        elapsed = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i,j,0))
                elif grid[i][j] == 1:
                    ones += 1
        
        
        while queue and ones > 0:
            row, col, time = queue.popleft()

            nbrs = [(row+1,col),(row,col+1),(row,col-1),(row-1,col)]

            for row, col in nbrs:
                if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]): continue
                if grid[row][col] != 1: continue

                grid[row][col] = 2
                ones -= 1



                if time + 1 > elapsed: elapsed = time + 1

                queue.append((row,col,time+1))
        
        if ones == 0: return elapsed
        else: return -1
        