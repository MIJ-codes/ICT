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
    // every letter to capital
    strupr(str);
    printf("Upper case: ");
    puts(str);
    // every letter to small letter
    strlwr(str);
    printf("Lower case: ");
    puts(str);
    return 0;
}
