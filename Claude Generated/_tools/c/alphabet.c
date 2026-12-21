/*@
title: Print a to z (for with char)
flow:
  set ch = 'a'
  while ch <= 'z'
    out ch
    next ch = ch + 1
@*/
#include <stdio.h>

int main()
{
    char ch;

    // a char is a number (its ASCII code),
    // so it can count too
    for (ch = 'a'; ch <= 'z'; ch++)
    {
        printf("%c ", ch);
    }
    printf("\n");
    return 0;
}
