class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        total_time = []

        for time in timePoints:
            hours, minutes = time.split(":")
            total_time.append(int(hours) * 60 + int(minutes))

        total_time.sort()

        answer = 1440 - total_time[-1] + total_time[0]

        for i in range(1, len(total_time)):
            difference = total_time[i] - total_time[i - 1]
            answer = min(answer, difference)

        return answer