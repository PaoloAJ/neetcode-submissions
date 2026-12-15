class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # input: 1 int (target), 2 lists (position & speed (mph))
        # output: how many car fleets once target has been reached (int)

        '''
        brainstorm
        - sorting + monotonic stack (strictly increasing )
            - sort the position in descending order
            - calculate the time: time = (target - position) / speed

        ex:
        [4, 1, 0, 7] -> [7, 4, 1, 0]
        pos: [7, 4, 1, 0]
        speed: [1, 2, 2, 1] (mph)
        time: [3, 3, 4.5, 10] (hour)
        stack: [3]
        '''

        number_of_fleets = 0
        stack = []
        cars = sorted(zip(position, speed), reverse=True)
        # stack.append(targetcars[0][0])
        for position, speed in cars:
            time = (target - position) / speed
            if not stack:
                stack.append(time)
            elif time > stack[-1]:
                stack.append(time)

        number_of_fleets = len(stack)
        return number_of_fleets