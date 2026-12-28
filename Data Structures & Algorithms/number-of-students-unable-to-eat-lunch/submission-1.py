class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
       
       queue = deque(students)
       hungryStudents = len(students)
       rotation = 0

       while queue:
        if queue[0] == sandwiches[0]:
            queue.popleft()
            sandwiches.pop(0)
            hungryStudents -= 1
            rotation = 0
        else:
            queue.append(queue[0])
            queue.popleft()
            rotation += 1
            if rotation == len(queue):
                break
            
       return hungryStudents




    
   