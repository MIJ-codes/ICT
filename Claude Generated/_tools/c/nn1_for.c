/*@
title: Sum 1x2 + 2x3 + ... + n(n+1) (for)
variant: for loop
input: 100
flow:
  in n
  set sum = 0, i = 1
  while i <= n
    set sum = sum + i * (i + 1)
    next i = i + 1
  out sum
@*/
#include <stdio.h>

int main()
{
    int n, i;
    long sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    for (i = 1; i <= n; i++)
    {
        // the term i is i x (i + 1)
        sum = sum + i * (i + 1);
    }
    printf("Sum = %ld\n", sum);
    return 0;
}
