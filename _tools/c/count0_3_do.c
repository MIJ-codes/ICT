/*@
title: Print 0 to 3 (do-while)
flow:
  set i = 0
  do
    out i
    next i = i + 1
  while i < 4
@*/
#include <stdio.h>

int main()
{
    int i;

    i = 0;
    do  // the body runs first ...
    {
        printf("%d\n", i);
        i = i + 1;
    // ... then the test (note the ;)
    } while (i < 4);
    return 0;
}
