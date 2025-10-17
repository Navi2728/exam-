def  check_palindrome(n):
    if n==n[::-1]:
        print('palindrome')
    else:
        print('not palindrome')
str=input('enter a string:')
check_palindrome(str)
