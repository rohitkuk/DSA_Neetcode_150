class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        arrival_time = [(target - p) / s for p, s in cars]
        stack = []
        for t in arrival_time:
            if len(stack) == 0:
                stack.append(t)
            elif t<=stack[-1]:
                continue
            else:
                stack.append(t)
        return len(stack)

        

