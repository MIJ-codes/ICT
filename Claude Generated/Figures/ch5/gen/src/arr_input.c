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
