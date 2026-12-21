/*@
title: Length of a string (strlen)
input: Adnan Jaame
flow:
  in str
  set len = strlen(str)
  out len
@*/
#include <stdio.h>
#include <string.h>  // strlen() is in string.h

int main()
{
    char str[100];
    int len;

    printf("Enter a string: ");
    gets(str);
    // counts the characters (the space too, not '\0')
    len = strlen(str);
    printf("Length of the string = %d\n", len);
    return 0;
}
