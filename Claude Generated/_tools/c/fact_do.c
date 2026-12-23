/*@
title: Factorial of n (do...while)
variant: do...while loop
input: 5
flow:
  in n
  set fact = 1, i = 1
  do
    set fact = fact * i
    next i = i + 1
  while i <= n
  out fact
@*/
#include <stdio.h>

int main()
{
    int n, i;
    long fact;

    printf("Enter n: ");
    scanf("%d", &n);

    fact = 1;
    i = 1;
    do
    {
        fact = fact * i;
        i = i + 1;
    } while (i <= n);
    printf("Factorial = %ld\n", fact);
    return 0;
}
