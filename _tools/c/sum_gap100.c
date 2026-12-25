/*@
title: Sum 1 + 2 + 4 + 7 + 11 + ... up to 100 (for)
flow:
  set sum = 0, t = 1, i = 1
  while t <= 100
    set sum = sum + t
    set t = t + i
    next i = i + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int i, t, sum;

    sum = 0;
    t = 1;
    // stop when the term passes 100
    for (i = 1; t <= 100; i++)
    {
        sum = sum + t;
        t = t + i;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
