/*@
title: Store five values in an array and print them
flow:
  set roll[5] = {6, 3, 4, 5, 9}, i = 0
  while i < 5
    out roll[i]
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    // 5 boxes: roll[0] to roll[4]
    int roll[5] = {6, 3, 4, 5, 9};
    int i;

    // the index goes 0, 1, 2, 3, 4
    for (i = 0; i < 5; i++)
    {
        printf("%d ", roll[i]);
    }
    printf("\n");
    return 0;
}
