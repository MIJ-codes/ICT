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
    scanf("%o", &a);  // %o reads an octal number
    printf("Decimal number: %d\n", a);
    printf("Hexadecimal number: %x\n", a);
    return 0;
}
