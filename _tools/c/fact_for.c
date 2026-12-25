/*@
title: Factorial of n (for)
variant: for loop
input: 5
flow:
  in n
  set fact = 1, i = 1
  while i <= n
    set fact = fact * i
    next i = i + 1
  out fact
@*/
#include <stdio.h>

int main()
{
    int n, i;
    // factorials grow fast: long
    long fact;

    printf("Enter n: ");
    scanf("%d", &n);

    // a product starts at 1, not 0
    fact = 1;
    for (i = 1; i <= n; i++)
    {
        fact = fact * i;
    }
    printf("Factorial = %ld\n", fact);
    return 0;
}
