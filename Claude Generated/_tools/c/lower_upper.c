/*@
title: Small letter to capital letter
input: a
flow:
  in sl
  set cl = sl - 32
  out cl
@*/
#include <stdio.h>

int main()
{
    char sl, cl;

    printf("Enter a small letter: ");
    scanf("%c", &sl);
    // 'a'=97, 'A'=65: so subtract 32
    cl = sl - 32;
    printf("Capital letter: %c\n", cl);
    return 0;
}
