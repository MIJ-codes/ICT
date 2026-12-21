/*@
title: Positive, negative or zero (if)
run: 15
run: -4
run: 0
flow:
  in n
  if n > 0
    out "Positive"
  if n < 0
    out "Negative"
  if n == 0
    out "Zero"
@*/
#include <stdio.h>

int main()
{
    int n;

    printf("Enter a number: ");
    scanf("%d", &n);

    // every if is checked; only a true one prints
    if (n > 0)
    {
        printf("%d is positive.\n", n);
    }
    if (n < 0)
    {
        printf("%d is negative.\n", n);
    }
    if (n == 0)
    {
        printf("The number is zero.\n");
    }
    return 0;
}
