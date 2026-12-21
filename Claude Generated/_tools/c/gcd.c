/*@
title: GCD of two numbers (while)
run: 48 18
run: 17 5
flow:
  in a, b
  while b != 0
    set r = a % b
    set a = b
    next b = r
  out a
@*/
#include <stdio.h>

int main()
{
    int a, b, r;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    // (a, b) becomes (b, a % b) until b is 0
    while (b != 0)
    {
        r = a % b;
        a = b;
        b = r;
    }
    printf("GCD = %d\n", a);
    return 0;
}
