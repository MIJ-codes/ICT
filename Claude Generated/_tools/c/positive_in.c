/*@
title: Read until a positive number is given (continue and break)
input: -12
input: 12
flow:
  forever
    in a
    if a < 0
      continue
    else
      break
  out a
@*/
#include <stdio.h>

int main()
{
    int a;

    // no condition: an infinite loop
    for ( ; ; )
    {
        printf("Enter a positive number: ");
        scanf("%d", &a);
        if (a < 0)
        {
            // negative: ask again
            continue;
        }
        else
        {
            // positive: leave the loop
            break;
        }
    }
    printf("You entered %d\n", a);
    return 0;
}
