/*@
title: Sum 1 + 3 + 5 + ... + n (for)
variant: for loop
input: 9
flow:
  in n
  set sum = 0, i = 1
  while i <= n
    set sum = sum + i
    next i = i + 2
  out sum
@*/
#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    // first term 1, difference 2
    for (i = 1; i <= n; i = i + 2)
    {
        sum = sum + i;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
