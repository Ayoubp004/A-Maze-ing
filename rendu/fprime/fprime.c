#include <stdio.h>
#include <stdlib.h>


void factory(int number)
{
    if (number <= 0)
        return;
    int i = 2;
    int first = 1;
    while (number != 1)
    {
        if (number % i == 0)
        {
            if (first == 0)
                printf("%s", "*");
            printf("%d", i);
            first = 0;
            number = number / i;
        }
        else
            i++;
    }
}


int main(int ac, char **av)
{
    if (ac == 2)
    {
        factory(atoi(av[1]));
    }
    printf("%s", "\n");
}
