/*@
title: Sum 1 + 2 + 4 + 8 + ... + n (for)
input: 64
flow:
  in n
  set sum = 0, t = 1
  while t <= n
    set sum = sum + t
    next t = t * 2
  out sum
@*/
#include <stdio.h>

int main()
{
    int n, t, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    for (t = 1; t <= n; t = t * 2)
    {
        sum = sum + t;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
