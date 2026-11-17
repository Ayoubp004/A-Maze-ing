#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>

int checker(int number)
{
    int i = 2;
    while(number - i > 0)
    {
        int result = number % i;
        if (result == 0)
            return 0;
        i++;
    }
    return 1;

}

int atoi(const char *str)
{
    int i = 0;
    int result = 0;
    int sign = 1;
    while(str[i] == 32 || str[i] == '\t')
        i++;
    while(str[i] == '-' || str[i] == '+')
    {
        if (str[i] == '-')
            sign = -1;
        i++;
    }
    while(str[i] >= '0' && str[i] <= '9')
    {
        result = result * 10 + str[i] - 48;
        i++;
    }
    return (result * sign);
}

void int_str(int number)
{
    int c;
    c = (number / 10) + 48;
    write(1, &c, 1);
    c = (number % 10) + 48;
    write (1, &c, 1);
}

int main (int ac, char **av)
{
    if (ac == 2)
    {
        int len = atoi(av[1]);
        int size = len;
        if (len > 0)
        {
            int i = 0;
            int total = 0;
            while(len > 1)
            {
                if (checker(len) == 1)
                    total = total + (len);
                len--;
            }
            int_str(total);
            write(1, "\n", 1);
        }
    }
    else
        write(1, "0\n", 2);
}