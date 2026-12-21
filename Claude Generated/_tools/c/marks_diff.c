/*@
title: Difference between two marks
input: 85 72
flow:
  in x, y
  set d = x - y
  out d
@*/
#include <stdio.h>

int main()
{
    int x, y, d;

    printf("Marks of Sumaiya and Jafrin: ");
    scanf("%d %d", &x, &y);
    d = x - y;
    printf("Difference = %d\n", d);
    return 0;
}
