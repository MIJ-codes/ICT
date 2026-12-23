/*@
title: GCD of three numbers
input: 15 5 10
flow:
  in a, b, c
  set x = the smallest of a, b, c
  while x >= 1
    if a % x == 0 && b % x == 0 // && c % x == 0
      set gcd = x
      break
    next x = x - 1
  out gcd
@*/
#include <stdio.h>

int main()
{
    int a, b, c, x, gcd;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    // start at the smallest number
    x = (a < b) ? (a < c ? a : c)
                : (b < c ? b : c);
    // go down; the first common
    // divisor is the greatest one
    for ( ; x >= 1; x--)
    {
        if (a % x == 0 && b % x == 0
            && c % x == 0)
        {
            gcd = x;
            break;
        }
    }
    printf("GCD = %d\n", gcd);
    return 0;
}
