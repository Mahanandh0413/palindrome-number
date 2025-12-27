def is_palindrome(num):
    original = num
    reversed_num = 0
    
    # Reverse the number using a loop
    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num = num // 10
    
    # Check if reversed number is same as original
    if original == reversed_num:
        return True
    else:
        return False

# Input from user
number = int(input("Enter a number: "))
if is_palindrome(number):
    print(number, "is a palindrome.")
else:
    print(number, "is not a palindrome.")
