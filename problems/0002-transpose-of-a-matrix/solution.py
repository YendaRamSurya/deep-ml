def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    len_rows = len(a)
    len_cols = len(a[0])
    # brute force simple 
    transpose_list = [[0 for j in range(len_rows)] for i in range(len_cols) ]

    for i in range(len_rows):
        for j in range(len_cols):
            transpose_list[j][i] = a[i][j]
    return transpose_list
            

