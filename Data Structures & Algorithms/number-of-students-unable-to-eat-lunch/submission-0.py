class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
       
        hungryStudents = len(students)
        count = Counter(students)

        for s in sandwiches:
            if count[s] > 0:
                hungryStudents -= 1
                count[s] -= 1
            else:
                return hungryStudents

        return hungryStudents




    
   