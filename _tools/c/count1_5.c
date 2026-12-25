/*@
title: Print 1 to 5 (for)
flow:
  set i = 1
  while i <= 5
    out i
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    int i;

    // i = 1: start here
    // i <= 5: keep going while true
    // i++: add 1 after each round
    for (i = 1; i <= 5; i++)
    {
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
