import sys

# اطلب من المستخدم إدخال كلمة معينة
user_input = input("Enter 'success' to exit with 0, or anything else to fail: ")

if user_input.lower() == 'success':
    print("Everything went fine!")
    sys.exit(0)  # هذا سيجعل $? تساوي 0
else:
    print("Oops! Something went wrong.")
    sys.exit(1)  # هذا سيجعل $? تساوي 1 