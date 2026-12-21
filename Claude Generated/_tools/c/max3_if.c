/*@
title: Largest of three numbers (if)
input: 12 45 30
flow:
  in a, b, c
  set max = a
  if b > max
    set max = b
  if c > max
    set max = c
  out max
@*/
#include <stdio.h>

int main()
{
    int a, b, c, max;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    max = a;      // first guess: a is the largest
    // b is bigger than the largest so far
    if (b > max)
    {
        max = b;
    }
    // c is bigger than the largest so far
    if (c > max)
    {
        max = c;
    }
    printf("Largest = %d\n", max);
    return 0;
}
