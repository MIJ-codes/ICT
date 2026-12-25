/*@
title: Sum of 7 terms of 3 + 9 + 27 + ... (for)
flow:
  set sum = 0, t = 3, i = 1
  while i <= 7
    set sum = sum + t
    set t = t * 3
    next i = i + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int i, t, sum;

    sum = 0;
    t = 3;
    for (i = 1; i <= 7; i++)
    {
        sum = sum + t;
        // next term: 3 times this one
        t = t * 3;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
