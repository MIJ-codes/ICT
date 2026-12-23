/*@
title: Factorial with a recursive function
input: 6
flow:
  in n
  call f = factorial(n)
  out f
@*/
#include <stdio.h>

long factorial(int n);

int main()
{
    int n;
    long f;

    printf("Enter n: ");
    scanf("%d", &n);
    f = factorial(n);
    printf("Factorial = %ld\n", f);
    return 0;
}

// the function calls itself
long factorial(int n)
{
    long r;

    // the terminating condition
    if (n <= 1)
    {
        r = 1;
    }
    else
    {
        // n! = n x (n - 1)!
        r = n * factorial(n - 1);
    }
    return r;
}
