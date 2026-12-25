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
