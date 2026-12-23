/*@
title: Sum of two numbers with a function
input: 10
input: 6
flow:
  in a, b
  call sum = add(a, b)
  out sum
@*/
#include <stdio.h>

// prototype: tells the compiler about add()
int add(int x, int y);

int main()
{
    int a, b, sum;

    printf("First number: ");
    scanf("%d", &a);
    printf("Second number: ");
    scanf("%d", &b);
    // call: a and b are the actual parameters
    sum = add(a, b);
    printf("Sum = %d\n", sum);
    return 0;
}

// definition: x and y are formal parameters
int add(int x, int y)
{
    int r;

    r = x + y;
    // send the answer back to main()
    return r;
}
