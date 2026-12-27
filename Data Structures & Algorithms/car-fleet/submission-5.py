class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets = 0
        stack = [int(target - cars[0][0]) / cars[0][1]]
        for i in range(1, len(cars)):
            time = (target - cars[i][0]) / cars[i][1]

            if time > stack[-1]:
                stack.append(time)
        return len(stack)
