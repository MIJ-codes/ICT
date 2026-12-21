/*@
title: Largest of three numbers (nested if-else)
run: 12 45 30
run: 50 7 21
flow:
  in a, b, c
  if a > b
    if a > c
      set max = a
    else
      set max = c
  else
    if b > c
      set max = b
    else
      set max = c
  out max
@*/
#include <stdio.h>

int main()
{
    int a, b, c, max;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    if (a > b)
    {
        // a beat b; now compare a with c
        if (a > c)
        {
            max = a;
        }
        else
        {
            max = c;
        }
    }
    else
    {
        // b beat a; now compare b with c
        if (b > c)
        {
            max = b;
        }
        else
        {
            max = c;
        }
    }
    printf("Largest = %d\n", max);
    return 0;
}
