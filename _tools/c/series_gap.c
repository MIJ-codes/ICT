/*@
title: Print 1 2 4 7 11 16 (for)
input: 6
flow:
  in n
  set t = 1, i = 1
  while i <= n
    out t
    set t = t + i
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    int n, i, t;

    printf("How many terms: ");
    scanf("%d", &n);

    t = 1;
    for (i = 1; i <= n; i++)
    {
        printf("%d ", t);
        // the gap grows: +1, +2, +3, ...
        t = t + i;
    }
    printf("\n");
    return 0;
}
