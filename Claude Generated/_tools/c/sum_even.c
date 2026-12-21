/*@
title: Sum of even numbers 1 to 100 (continue)
flow:
  set sum = 0, a = 1
  while a <= 100
    if a % 2 != 0
      continue
    set sum = sum + a
    next a = a + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int a, sum = 0;

    for (a = 1; a <= 100; a++)
    {
        if (a % 2 != 0)  // odd: skip it
        {
            continue;
        }
        sum = sum + a;
    }
    printf("Even sum = %d\n", sum);
    return 0;
}
