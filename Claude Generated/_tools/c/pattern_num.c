/*@
title: Number triangle 1 / 1 2 / 1 2 3 (nested for)
input: 4
flow:
  in n
  set i = 1
  while i <= n
    set j = 1
    while j <= i
      out j
      next j = j + 1
    out new line
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    int n, i, j;

    printf("How many lines: ");
    scanf("%d", &n);

    // outer loop: one round per line
    for (i = 1; i <= n; i++)
    {
        // inner loop: line i has i numbers
        for (j = 1; j <= i; j++)
        {
            printf("%d ", j);
        }
        // the line is finished
        printf("\n");
    }
    return 0;
}
