/*@
title: Print 0 to 3 (while)
flow:
  set i = 0
  while i < 4
    out i
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    int i;

    i = 0;         // 1. starting value
    // 2. test first; true: run the body
    while (i < 4)
    {
        printf("%d\n", i);
        // 3. update, then back to the test
        i = i + 1;
    }
    return 0;
}
