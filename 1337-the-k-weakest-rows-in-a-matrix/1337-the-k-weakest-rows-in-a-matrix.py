from typing import List

class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        num_rows, num_cols = len(mat), len(mat[0])

        def count_soldiers(row: List[int]) -> int:
            
            left, right = 0, num_cols - 1
            first_zero_index = -1

            while left <= right:
                mid = (left + right) // 2
                if row[mid] == 0:
                    
                    first_zero_index = mid
                    right = mid - 1
                else:
                    
                    left = mid + 1

            return num_cols if first_zero_index == -1 else first_zero_index

        soldier_counts = [count_soldiers(row) for row in mat]

        row_indices = list(range(num_rows))
        row_indices.sort(key=lambda i: soldier_counts[i])

        return row_indices[:k]
