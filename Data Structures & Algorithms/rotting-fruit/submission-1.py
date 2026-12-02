class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        R, C = len(grid), len(grid[0])
        fresh = 0
        time = 0
        q = deque()

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    fresh+=1
        

        while q and fresh>0:
            for oranges in range(len(q)):
                r,c = q.popleft()
                for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
                    nr = r+dr
                    nc = c+dc
                    if 0<=nr<R and 0<=nc<C and grid[nr][nc]==1:
                        grid[nr][nc] = 2
                        fresh-=1
                        q.append((nr,nc))
            time += 1
        print(time)

        return time if fresh==0 else -1    

