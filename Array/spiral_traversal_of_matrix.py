
class Solution:
    def spiralOrder(self, matrix):
        arr = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while left <= right and top <= bottom:

            # Left to right
            for i in range(left, right + 1):
                arr.append(matrix[top][i])
            top += 1

            # Top to bottom
            for i in range(top, bottom + 1):
                arr.append(matrix[i][right])
            right -= 1

            # Right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    arr.append(matrix[bottom][i])
                bottom -= 1

            # Bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    arr.append(matrix[i][left])
                left += 1

        return arr
