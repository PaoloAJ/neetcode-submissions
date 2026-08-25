class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        currentRow = m // 2
        lastSeenRow = -10

        while 0 <= currentRow < m:
            lowestRowPrice = matrix[currentRow][0]
            highestRowPrice = matrix[currentRow][n - 1]
            
            if lowestRowPrice <= target <= highestRowPrice:
                if target == lowestRowPrice or target == highestRowPrice:
                    return True
                # print("Found row")
                left = 0
                right = n - 1
                while left <= right:
                    middle = (left + right) // 2
                    if matrix[currentRow][middle] < target:
                        left = middle + 1
                    elif matrix[currentRow][middle] > target:
                        right = middle - 1
                    else:
                        return True
                return False
            elif target < lowestRowPrice:
                # print("Moving row - 1")
                if currentRow - 1 == lastSeenRow:
                    # print("Target < lowestRowPrice")
                    return False
                lastSeenRow = currentRow
                currentRow -= 1
            elif target > lowestRowPrice:
                if currentRow + 1 == lastSeenRow:
                    # print("Target < highestRowPrice")
                    return False
                lastSeenRow = currentRow
                currentRow += 1

        # print("Default False")
        return False
                
