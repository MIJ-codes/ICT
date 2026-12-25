/*@
title: Even or odd (if-else)
input: 7
flow:
  in n
  if n % 2 == 0
    out "Even"
  else
    out "Odd"
@*/
#include <stdio.h>

int main()
{
    int n;

    printf("Enter a number: ");
    scanf("%d", &n);

    // remainder 0: n is divisible by 2
    if (n % 2 == 0)
    {
        printf("%d is even.\n", n);
    }
    else  // any other remainder
    {
        printf("%d is odd.\n", n);
    }
    return 0;
}
