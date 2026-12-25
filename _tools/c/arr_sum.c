/*@
title: Sum and average of n numbers in an array
input: 3
input: 8
input: 6
input: 10
flow:
  in n
  set sum = 0, i = 0
  while i < n
    in a[i]
    set sum = sum + a[i]
    next i = i + 1
  set avg = sum / n
  out sum, avg
@*/
#include <stdio.h>

int main()
{
    // room for at most 100 numbers
    int a[100];
    int n, i, sum;
    float avg;

    printf("How many numbers: ");
    scanf("%d", &n);

    sum = 0;
    for (i = 0; i < n; i++)
    {
        printf("Number %d: ", i + 1);
        scanf("%d", &a[i]);
        sum = sum + a[i];
    }
    // (float): keep the fraction
    avg = (float) sum / n;
    printf("Sum = %d\n", sum);
    printf("Average = %.2f\n", avg);
    return 0;
}
