/*@
title: Decimal to octal and hexadecimal
input: 10
flow:
  in a
  out a with %o and %x
@*/
#include <stdio.h>

int main()
{
    int a;

    printf("Decimal number: ");
    // %d reads a decimal number
    scanf("%d", &a);
    // %o prints it in octal
    printf("Octal: %o\n", a);
    // %x prints it in hexadecimal
    printf("Hexadecimal: %x\n", a);
    return 0;
}
