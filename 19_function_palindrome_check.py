def check_palindrome(word):
    reversed_text= word[::-1]
    if word==reversed_text:
        return True
    else:
        return False
x=input("Enter a word:")
result=check_palindrome(x)
print(result)
