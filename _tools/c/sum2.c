/*@
title: Sum of two numbers
input: 5 6
flow:
  in a, b
  set sum = a + b
  out sum
@*/
#include <stdio.h>

int main()
{
    int a, b, sum;                // three boxes: two inputs, one answer

    printf("Enter two numbers: ");    // ask the user
    scanf("%d %d", &a, &b);       // read two ints; &a = address of a

    sum = a + b;                  // calculate first, keep it in sum
    printf("Sum = %d\n", sum);    // %d is replaced by sum's value
    return 0;
}
