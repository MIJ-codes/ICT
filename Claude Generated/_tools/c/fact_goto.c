/*@
title: Factorial, asking again for a negative number (goto)
input: -12
input: 7
flow:
  forever
    in x
    if x < 0
      out "Negative number not allowed"
      continue
    break
  set fact = 1, i = 2
  while i <= x
    set fact = fact * i
    next i = i + 1
  out fact
@*/
#include <stdio.h>

int main()
{
    int x, i;
    long fact;

again:
    printf("Enter a positive integer: ");
    scanf("%d", &x);
    if (x < 0)
    {
        printf("Negative number not allowed.\n");
        goto again;
    }

    fact = 1;
    for (i = 2; i <= x; i++)
    {
        fact = fact * i;
    }
    printf("Factorial = %ld\n", fact);
    return 0;
}
