# ideas
# for each temperature, search the rest of the array and find higher temperature.
# if found, save answer[i] as the distance. Otw, save answer[i] = 0;
# time complexity - O(n²) | space complexity - O(1)
# how to improve that?
# lets try a stack
# monotonic decreasing stack
# whenever I process a new temperature t, I keep removing stack elements until I find one greater  or equal to t. Update answers while removing.
# save tuples of (temperature, index), so I can compute number of days
# in the end, assign answer = 0 for all remaining stack values.
# time - O(n), space - O(n)
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        answer = [0]*len(temperatures)

        for day,t in enumerate(temperatures):
            # if t is warmer than stack top
            while (len(stack) > 0 and t > stack[-1][0]):
                update_temperature = stack[-1]
                stack.pop()
                answer[update_temperature[1]] = day - update_temperature[1]
            
            stack.append((t, day))
        
        return answer