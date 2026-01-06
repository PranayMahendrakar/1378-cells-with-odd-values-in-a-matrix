class Solution:
    def oddCells(self, m: int, n: int, indices: List[List[int]]) -> int:
        # Track parity of increments per row/col
        # Cell is odd iff (row_increments + col_increments) is odd
        # Time: O(k + m + n), Space: O(m + n) where k = len(indices)
        row_odd = [0] * m  # Track if row has odd increments
        col_odd = [0] * n  # Track if col has odd increments
        
        for r, c in indices:
            row_odd[r] ^= 1
            col_odd[c] ^= 1
        
        odd_rows = sum(row_odd)
        odd_cols = sum(col_odd)
        
        # Cell (i,j) is odd if exactly one of row_odd[i], col_odd[j] is 1
        return odd_rows * (n - odd_cols) + odd_cols * (m - odd_rows)