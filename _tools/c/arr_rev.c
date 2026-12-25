/*@
title: Five numbers in reverse order
input: 10
input: 20
input: 30
input: 40
input: 50
flow:
  set i = 0
  while i < 5
    in a[i]
    next i = i + 1
  set i = 4
  while i >= 0
    out a[i]
    next i = i - 1
@*/
#include <stdio.h>

int main()
{
    int a[5];
    int i;

    for (i = 0; i < 5; i++)
    {
        printf("Number %d: ", i + 1);
        scanf("%d", &a[i]);
    }
    printf("In reverse order: ");
    // from the last index (4) down to 0
    for (i = 4; i >= 0; i--)
    {
        printf("%d ", a[i]);
    }
    printf("\n");
    return 0;
}
