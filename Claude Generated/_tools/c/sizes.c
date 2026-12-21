/*@
title: Size of the data types
flow:
  set c = sizeof(char), i = sizeof(int)
  set f = sizeof(float), d = sizeof(double)
  out c, i, f, d
@*/
#include <stdio.h>

int main()
{
    int c, i, f, d;

    // sizeof gives the number of bytes a type uses
    c = sizeof(char);
    i = sizeof(int);
    f = sizeof(float);
    d = sizeof(double);

    printf("Char size: %d byte\n", c);
    printf("Integer size: %d bytes\n", i);
    printf("Float size: %d bytes\n", f);
    printf("Double size: %d bytes\n", d);
    return 0;
}
