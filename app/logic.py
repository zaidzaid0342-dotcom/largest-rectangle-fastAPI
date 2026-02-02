from typing import List, Tuple


def largest_rectangle(matrix: List[List[int]]) -> Tuple[int, int]:
    rows, cols = len(matrix), len(matrix[0])

    max_area = 0
    max_number = matrix[0][0]

    unique_numbers = set(num for row in matrix for num in row)

    for number in unique_numbers:
        heights = [0] * cols

        for r in range(rows):
            
            for c in range(cols):
                if matrix[r][c] == number:
                    heights[c] += 1
                else:
                    heights[c] = 0

            
            stack = []
            for i in range(cols + 1):
                curr_height = heights[i] if i < cols else 0

                while stack and curr_height < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    w = i if not stack else i - stack[-1] - 1

                    
                    if w > h:   
                        area = h * w
                        if area > max_area:
                            max_area = area
                            max_number = number

                stack.append(i)

    return max_number, max_area
