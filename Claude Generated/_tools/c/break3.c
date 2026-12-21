/*@
title: Stop the loop at 3 (break)
flow:
  set a = 1
  while a <= 6
    out a
    if a == 3
      break
    next a = a + 1
@*/
#include <stdio.h>

int main()
{
    int a;

    for (a = 1; a <= 6; a++)
    {
        printf("%d\n", a);
        if (a == 3)
        {
            // leave the loop now; 4, 5, 6 are never printed
            break;
        }
    }
    return 0;
}
