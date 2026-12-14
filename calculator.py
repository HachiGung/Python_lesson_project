main_again = 1 

# ပေါင်းနုတ်လုပ်မည် ဟာက ဂဏန်းတစ်ခုကို ထည့်သွင်းပြီး အမှန်တကယ်နံပါတ်ဖြစ်မဖြစ် စစ်ဆေးရန် function ဖြစ်ပါတယ်။
def check_value(value):
    while True:
        z = input(value)
        try:
            return float(z)
        except ValueError:
            print("မှားနေတယ်။ ကျေးဇူးပြု၍ အမှန်တကယ်နံပါတ်တစ်ခုကို ထည့်ပါ။")  
#ပေါင်းနုတ်မြောက်စား function များ
def add(a,b):
    result = a+b
    return print(result)
def odd(a,b):
    result = a-b
    return print(result)
def multi(a,b):
    result = a*b
    return print(result)
def devi(a,b):
    if b == 0:
        print("Error zero not allowed")
    else:
        result = a/b
        return print(result)

while (main_again == 1):
    #opertor မှားမှန်စစ်သည့် loop
    operator = input("Enter an operator (+, -, *, /):")
    while operator not in ['+','-','*','/']:
        operator = input("Invalid operator. Please enter one of + , - , * , /:")
    number_one = check_value("inset number:")
    number_two = check_value("inset number:")



    if operator == '+':
        result = add(float(number_one), float(number_two))
        print("Result:", result)
    elif operator == '-':
        odd(number_one,number_two)
    elif operator == '*':
        multi(number_one,number_two)
    elif operator == '/':
        devi(number_one,number_two)
    main_again = int(input("Do you want to perform another calculation? Enter 1 for Yes or 0 for No:"))
print("Thank you for using the calculator. Goodbye!")