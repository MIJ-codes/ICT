/*@
title: Thank you five times (for)
flow:
  set a = 1
  while a <= 5
    out "Thank"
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
        printf(" you");
    }
    printf("\n");
    return 0;
}
