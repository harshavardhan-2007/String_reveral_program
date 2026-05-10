def String_reversal(s):
    reversed_str=""
    for char in s:
        reversed_str=char+reversed_str
    return reversed_str

text=input("Enter a string to be reversed: ")
result=String_reversal(text)
print("Reversed String: ",result)

