    """
*        *
**      **
***    ***
****  ****
**********
**********
****  ****
***    ***
**      **
*        *

    """
    
n = 5

# Upper half
for i in range(1, n + 1):
    stars = "*" * i
    spaces = " " * (2 * (n - i))
    print(stars + spaces + stars)

# Lower half
for i in range(n, 0, -1):
    stars = "*" * i
    spaces = " " * (2 * (n - i))
    print(stars + spaces + stars)
