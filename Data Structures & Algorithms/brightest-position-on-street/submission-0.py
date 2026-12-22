class Solution:
    def brightestPosition(self, lights: List[List[int]]) -> int:
        events = {}

        for position, radius in lights:
            left = position - radius
            right = position + radius
            events[left] = events.get(left,0) + 1
            events[right + 1] = events.get(right + 1, 0) - 1
        
        best = 0
        best_coord = None
        total = 0

        for coord in sorted(events):
            total += events[coord]
            if total > best:
                best = total
                best_coord = coord
        return best_coord