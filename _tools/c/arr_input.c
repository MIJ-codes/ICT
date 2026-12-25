/*@
title: Input the marks of five students and print them
input: 78
input: 98
input: 57
input: 86
input: 86
flow:
  set i = 0
  while i < 5
    in marks[i]
    next i = i + 1
  set i = 0
  while i < 5
    out marks[i]
    next i = i + 1
@*/
#include <stdio.h>

int main()
{
    int marks[5];
    int i;

    printf("Enter marks for 5 students:\n");
    // one loop to put the values in
    for (i = 0; i < 5; i++)
    {
        // & before marks[i], as for a variable
        scanf("%d", &marks[i]);
    }
    printf("Marks of 5 students:\n");
    // another loop to print them
    for (i = 0; i < 5; i++)
    {
        printf("%d\n", marks[i]);
    }
    return 0;
}
