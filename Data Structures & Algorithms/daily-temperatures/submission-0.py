class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures) ==0:
            return []
        res = [0 for i in range(len(temperatures))]
        stack = [0]

        for i in range(1, len(temperatures)):
            if temperatures[i] > temperatures[stack[-1]]:
                while stack and temperatures[i] > temperatures[stack[-1]]:
                    l = stack.pop()
                    res[l] = i-l
                stack.append(i)
            else:
                stack.append(i)
        return res    