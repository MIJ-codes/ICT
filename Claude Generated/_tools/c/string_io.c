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
    // up to 24 characters + the end mark '\0'
    char str[25];

    printf("Type string: ");
    gets(str);  // reads the whole line, spaces too
    printf("Output string: ");
    // prints the string and then a new line
    puts(str);
    return 0;
}
