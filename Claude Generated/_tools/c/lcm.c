/*@
title: LCM of two numbers (while)
input: 12 18
flow:
  in a, b
  set x = a, y = b
  while y != 0
    set r = x % y
    set x = y
    next y = r
  set lcm = a * b / x
  out lcm
@*/
#include <stdio.h>

int main()
{
    int a, b, x, y, r, lcm;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    // work on copies: a and b are needed at the end
    x = a;
    y = b;
    // after this loop x is the GCD
    while (y != 0)
    {
        r = x % y;
        x = y;
        y = r;
    }
    // LCM = product / GCD
    lcm = a * b / x;
    printf("LCM = %d\n", lcm);
    return 0;
}
