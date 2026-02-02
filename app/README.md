<!-- Largest Rectangle in Matrix – FastAPI Service -->

## Problem Description
This service finds the largest rectangle formed by identical numbers in a 2D matrix.
The rectangle is defined as a group of adjacent cells containing the same number.

## Approach
- For each unique number in the matrix:
  - Convert the matrix into a binary representation
  - Build a histogram row-by-row
  - Apply the Largest Rectangle in Histogram algorithm using a monotonic stack
- Time complexity is optimized for matrices up to 100x100.

## API Endpoint

### POST /largest-rectangle

#### Request Body
```json
{
  "matrix": [[1, 2], [1, 2]]
}
