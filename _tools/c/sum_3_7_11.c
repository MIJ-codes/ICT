/*@
title: Sum of 30 terms of 3 + 7 + 11 + ... (for)
flow:
  set sum = 0, t = 3, i = 1
  while i <= 30
    set sum = sum + t
    set t = t + 4
    next i = i + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int i, t, sum;

    sum = 0;
    t = 3;
    for (i = 1; i <= 30; i++)
    {
        sum = sum + t;
        // the next term is 4 more
        t = t + 4;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
