/*@
title: Hexadecimal to decimal and octal
input: a
flow:
  in a (hexadecimal)
  out a with %d and %o
@*/
#include <stdio.h>

int main()
{
    int a;

    printf("Hexadecimal number: ");
    // %x reads a hexadecimal number
    scanf("%x", &a);
    printf("Decimal number: %d\n", a);
    printf("Octal number: %o\n", a);
    return 0;
}
