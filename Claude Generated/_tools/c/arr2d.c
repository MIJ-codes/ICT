/*@
title: Twelve numbers in 3 rows and 4 columns
flow:
  set marks[3][4] = {1, 2, ..., 12}, i = 0
  while i < 3
    set j = 0
    while j < 4
      out marks[i][j]
      next j = j + 1
    out new line
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    // 3 rows, 4 columns: one { } a row
    int marks[3][4] = {{1, 2, 3, 4},
                       {5, 6, 7, 8},
                       {9, 10, 11, 12}};
    int i, j;

    // outer loop: rows
    for (i = 0; i < 3; i++)
    {
        // inner loop: columns
        for (j = 0; j < 4; j++)
        {
            printf("%d\t", marks[i][j]);
        }
        printf("\n");
    }
    return 0;
}
