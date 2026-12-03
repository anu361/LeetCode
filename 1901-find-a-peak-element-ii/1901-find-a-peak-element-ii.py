class Solution:
    def findPeakGrid(self, mat):
        rows = len(mat)
        cols = len(mat[0])

        left = 0
        right = cols - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0

            for i in range(rows):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            value = mat[max_row][mid]

            left_value = mat[max_row][mid-1] if mid > 0 else -1
            right_value = mat[max_row][mid+1] if mid < cols-1 else -1

            if value > left_value and value > right_value:
                return [max_row, mid]

            elif value < right_value:
                left = mid + 1

            else:
                right = mid - 1

        return [-1, -1]