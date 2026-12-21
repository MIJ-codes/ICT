/*@
title: Number triangle 1 / 2 2 / 3 3 3 (nested for)
input: 4
flow:
  in n
  set i = 1
  while i <= n
    set j = 1
    while j <= i
      out i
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

    for (i = 1; i <= n; i++)
    {
        for (j = 1; j <= i; j++)
        {
            // print the line number, not j
            printf("%d ", i);
        }
        printf("\n");
    }
    return 0;
}
