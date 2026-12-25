/*@
title: Sum 1 + 2 + ... + n
variant: for loop
input: 5
flow:
  in n
  set sum = 0, i = 1
  while i <= n
    set sum = sum + i
    next i = i + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    for (i = 1; i <= n; i++)
    {
        sum = sum + i;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
