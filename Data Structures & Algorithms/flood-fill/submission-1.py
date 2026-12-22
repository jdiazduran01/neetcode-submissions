class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        rows, cols = len(image), len(image[0])
        
        if image[sr][sc] == color:
            return image
        
        original_color = image[sr][sc]

        image[sr][sc] = color

        q = deque()
        q.append((sr,sc))

        directions = [[1,0],[-1,0],[0,1],[0,-1]]

        while q:
            row, col = q.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (nr >= 0 and nc >= 0 and nr < rows and nc < cols and image[nr][nc] == original_color):
                    q.append((nr, nc))
                    image[nr][nc] = color
        return image
                
        
        