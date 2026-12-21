/*@
title: Reverse a string (strrev)
input: Adnan Jaame
flow:
  in str
  proc reverse str
  out str
@*/
#include <stdio.h>
#include <string.h>

int main()
{
    char str[100];

    printf("Enter a string: ");
    gets(str);
    // reverses the string in its own place
    strrev(str);
    printf("Reverse: ");
    puts(str);
    return 0;
}
