class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n

        for i in range(m-1):
            newRow = [1] * n
            for j in range(n-2, -1, -1):
                newRow[j] = newRow[j+1] + row[j]
            row = newRow
        return row[0]



'''
This code calculates the total number of unique paths from the top-left to the bottom-right of an m x n grid using bottom-up dynamic programming optimized to O(n) space. It begins by initializing row as an array of 1s to represent the bottom row of the grid, since any cell along the bottom edge has only one valid path straight right to the destination. Then, working upward through the remaining m - 1 rows, it creates a newRow (keeping its rightmost edge as 1 since you can only move straight down from there) and iterates backward from right to left, computing the unique paths for each cell by adding the paths from the cell directly to its right (newRow[j + 1]) and the cell directly below it (row[j]). After updating row to newRow at the end of each row pass, row[0] eventually holds the total number of unique paths starting from the top-left corner (0, 0)
'''