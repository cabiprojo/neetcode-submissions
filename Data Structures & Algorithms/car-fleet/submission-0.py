class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        paired = zip(position, speed)

        cars = sorted(paired, reverse = True)

        time = [ ((target - car[0]) / car[1]) for car in cars]

        stack = []

        for t in time:
            if not stack or t > stack[-1]:
                stack.append(t)

        return len(stack)
