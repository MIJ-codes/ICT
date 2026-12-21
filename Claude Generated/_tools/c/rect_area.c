/*@
title: Area of a rectangle
input: 12 5
flow:
  in a, b
  set area = a * b
  out area
@*/
#include <stdio.h>

int main()
{
    int a, b, area;

    printf("Enter length and width: ");
    scanf("%d %d", &a, &b);
    area = a * b;
    printf("Area of the rectangle = %d\n", area);
    return 0;
}
