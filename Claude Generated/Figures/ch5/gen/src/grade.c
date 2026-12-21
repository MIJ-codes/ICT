#include <stdio.h>

int main()
{
    int m;

    printf("Enter marks: ");
    scanf("%d", &m);

    // checked from the top: the first true one wins
    if (m >= 80)
    {
        printf("Grade: A+\n");
    }
    else if (m >= 70)
    {
        printf("Grade: A\n");
    }
    else if (m >= 60)
    {
        printf("Grade: A-\n");
    }
    else if (m >= 50)
    {
        printf("Grade: B\n");
    }
    else if (m >= 40)
    {
        printf("Grade: C\n");
    }
    else if (m >= 33)
    {
        printf("Grade: D\n");
    }
    else
    {
        printf("Grade: F\n");
    }
    return 0;
}
