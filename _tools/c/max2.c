/*@
title: Larger of two numbers
variant: if-else
run: 25 40
run: 9 3
flow:
  in a, b
  if a > b
    set max = a
  else
    set max = b
  out max
@*/
#include <stdio.h>

int main()
{
    int a, b, max;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    if (a > b)
    {
        max = a;
    }
    else
    {
        max = b;
    }
    printf("Larger = %d\n", max);
    return 0;
}
