/*@
title: Capital letter to small letter
input: A
flow:
  in cl
  set sl = cl + 32
  out sl
@*/
#include <stdio.h>

int main()
{
    char cl, sl;

    printf("Enter a capital letter: ");
    scanf("%c", &cl);
    // small = capital + 32
    sl = cl + 32;
    printf("Small letter: %c\n", sl);
    return 0;
}
