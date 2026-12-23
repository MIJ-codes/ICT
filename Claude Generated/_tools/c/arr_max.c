/*@
title: The largest of n numbers in an array
input: 5
input: 12
input: 10
input: 20
input: 30
input: 25
flow:
  in n
  set i = 0
  while i < n
    in a[i]
    next i = i + 1
  set max = a[0], i = 1
  while i < n
    if a[i] > max
      set max = a[i]
    next i = i + 1
  out max
@*/
#include <stdio.h>

int main()
{
    int a[100];
    int n, i, max;

    printf("How many numbers: ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Number %d: ", i + 1);
        scanf("%d", &a[i]);
    }

    // guess: the first one is the largest
    max = a[0];
    for (i = 1; i < n; i++)
    {
        // a bigger one replaces it
        if (a[i] > max)
        {
            max = a[i];
        }
    }
    printf("Largest = %d\n", max);
    return 0;
}
