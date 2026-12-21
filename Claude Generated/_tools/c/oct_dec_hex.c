/*@
title: Octal to decimal and hexadecimal
input: 177
flow:
  in a (octal)
  out a with %d and %x
@*/
#include <stdio.h>

int main()
{
    int a;

    printf("Octal number: ");
    // %o reads an octal number
    scanf("%o", &a);
    printf("Decimal: %d\n", a);
    printf("Hexadecimal: %x\n", a);
    return 0;
}
