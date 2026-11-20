class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0])
        qe = deque()
        time, fresh = 0,0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    qe.append([r,c])
        direction = [[0,1],[0,-1],[1,0],[-1,0]]
        while qe and fresh > 0:
            for i in range(len(qe)):
                r, c = qe.popleft()
                for dr,dc in direction:
                    row, col = dr + r, dc + c
                    if (row < 0 or col < 0 or row == len(grid) or col == len(grid[0]) or grid[row][col] != 1 ):
                        continue
                    grid[row][col] = 2
                    qe.append([row,col])
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
                
        









        