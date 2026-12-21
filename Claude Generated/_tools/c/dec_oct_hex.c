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
    scanf("%d", &a);  // %d reads a decimal number
    // %o prints it in octal
    printf("Octal number: %o\n", a);
    // %x prints it in hexadecimal
    printf("Hexadecimal number: %x\n", a);
    return 0;
}
