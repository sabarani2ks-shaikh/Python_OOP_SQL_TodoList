first_number= float(input("Enter First Number: " ))
chose_operator = str(input("Enter Operator: " ))
second_number= float(input("Enter Second Number: " ))

if chose_operator == "+":
    print("the sum is = "+ str(first_number + second_number))

elif chose_operator == "-":
    print("the difference is = "+ str(first_number - second_number))

elif chose_operator == "*":
    print("the product is = "+ str(first_number * second_number))
elif chose_operator == "/":
    print("the division is = "+ str(first_number / second_number))

else:
    print("the operator is = "+ str(chose_operator))