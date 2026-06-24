print("----- Temperature Converter -----")
#Take input
unit=input("Enter 'C' to convert Fahrenheit to Celsius or 'F' to convert Celsius to Fahrenheit: ")
#Conversion
if unit=="C":
    fahrenheit=float(input("Enter temperature in Fahrenheit: "))
    celsius=(fahrenheit-32)*5/9
    print(fahrenheit,"fahrenheit =",celsius,"celsius")
elif unit=="F":
    celsius=float(input("Enter temperature in Celsius: "))
    fahrenheit=(celsius*9/5)+32
    print(celsius,"celsius =",fahrenheit, "fahrenheit")
else:
    print("Invalid Unit")