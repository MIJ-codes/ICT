/*@
title: Sum 1 + 3 + 5 + ... + n (do...while)
variant: do...while loop
input: 9
flow:
  in n
  set sum = 0, i = 1
  do
    set sum = sum + i
    next i = i + 2
  while i <= n
  out sum
@*/
#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    do
    {
        sum = sum + i;
        i = i + 2;
    } while (i <= n);
    printf("Sum = %d\n", sum);
    return 0;
}
