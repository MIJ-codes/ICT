/*@
title: Thank you, with continue
flow:
  set a = 1
  while a <= 5
    out "Thank"
    if a == 2 || a == 4
      continue
    out " you"
    next a = a + 1
@*/
#include <stdio.h>

int main()
{
    int a;

    for (a = 1; a <= 5; a++)
    {
        printf("\nThank");
        if (a == 2 || a == 4)
        {
            // skip the rest; go to a++
            continue;
        }
        printf(" you");
    }
    printf("\n");
    return 0;
}
