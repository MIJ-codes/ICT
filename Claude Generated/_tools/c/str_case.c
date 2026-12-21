/*@
title: A string in capital and small letters (strupr, strlwr)
input: Adnan Jaame
flow:
  in str
  proc change str to capital letters
  out str
  proc change str to small letters
  out str
@*/
#include <stdio.h>
#include <string.h>

int main()
{
    char str[100];

    printf("Enter a string: ");
    gets(str);
    // every letter to capital (upper case)
    strupr(str);
    printf("Upper case: ");
    puts(str);
    strlwr(str);  // every letter to small letter
    printf("Lower case: ");
    puts(str);
    return 0;
}
