/*@
title: The largest of three numbers with a function
input: 25 40 12
flow:
  in a, b, c
  call m = max(a, b)
  call m = max(c, m)
  out m
@*/
#include <stdio.h>

int max(int x, int y);

int main()
{
    int a, b, c, m;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);
    // the same function, called twice
    m = max(a, b);
    m = max(c, m);
    printf("Maximum = %d\n", m);
    return 0;
}

// returns the larger of x and y
int max(int x, int y)
{
    int z;

    z = (x > y) ? x : y;
    return z;
}
