/*@
title: LCM of three numbers
input: 3 9 12
flow:
  in a, b, c
  set x = the largest of a, b, c
  while x <= a * b * c
    if x % a == 0 && x % b == 0 // && x % c == 0
      set lcm = x
      break
    next x = x + 1
  out lcm
@*/
#include <stdio.h>

int main()
{
    int a, b, c, x, lcm;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    // start at the largest number
    x = (a > b) ? (a > c ? a : c)
                : (b > c ? b : c);
    // go up; the first common
    // multiple is the least one
    for ( ; x <= a * b * c; x++)
    {
        if (x % a == 0 && x % b == 0
            && x % c == 0)
        {
            lcm = x;
            break;
        }
    }
    printf("LCM = %d\n", lcm);
    return 0;
}
