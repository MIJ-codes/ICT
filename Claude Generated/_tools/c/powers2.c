/*@
title: Print 1 2 4 8 16 (for)
flow:
  set t = 1
  while t <= 16
    out t
    next t = t * 2
@*/
#include <stdio.h>

int main()
{
    int t;

    // the update doubles t: 1 2 4 8 16
    for (t = 1; t <= 16; t = t * 2)
    {
        printf("%d ", t);
    }
    printf("\n");
    return 0;
}
