class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        if image[sr][sc] == color:
            return image

        original_color = image[sr][sc]
        image[sr][sc] = color

        rows, cols = len(image), len(image[0])

        q = deque()
        q.append((sr,sc))

        directions = [[1,0],[-1,0],[0,1],[0,-1]]

        while q:
            row, col = q.popleft()

            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (nr in range(rows) and nc in range(cols) and image[nr][nc] == original_color):
                    image[nr][nc] = color
                    q.append((nr,nc))
        return image



        