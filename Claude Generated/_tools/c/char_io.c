/*@
title: Read and show one character (getchar, putchar)
input: B
flow:
  in ch
  out ch
@*/
#include <stdio.h>

int main()
{
    char ch;

    printf("Input one character: ");
    // reads ONE character from the keyboard
    ch = getchar();
    printf("Output: ");
    putchar(ch);  // prints ONE character
    printf("\n");
    return 0;
}
