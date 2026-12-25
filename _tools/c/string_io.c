/*@
title: Read and show a line of text (gets, puts)
input: I Love Bangladesh.
flow:
  in str
  out str
@*/
#include <stdio.h>

int main()
{
    // 24 characters + the end mark '\0'
    char str[25];

    printf("Type string: ");
    // reads the whole line, spaces too
    gets(str);
    printf("Output string: ");
    // prints the string, then a new line
    puts(str);
    return 0;
}
