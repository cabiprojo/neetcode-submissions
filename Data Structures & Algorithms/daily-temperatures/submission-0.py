class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for idx, temp in enumerate(temperatures):
            
            while stack and temp > stack[-1][1]:
                top = stack.pop()
                res[top[0]] = idx - top[0]
            
            stack.append((idx, temp))

        return res
