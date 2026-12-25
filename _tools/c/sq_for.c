/*@
title: Sum of squares 1^2 + 2^2 + ... + n^2 (for)
variant: for loop
input: 5
flow:
  in n
  set sum = 0, i = 1
  while i <= n
    set sum = sum + i * i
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
        // add the square of the term
        sum = sum + i * i;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
