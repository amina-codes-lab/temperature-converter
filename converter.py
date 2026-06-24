#Unit Converter
print(" ------ Unit Converter ------")
#Take input from users
km=float(input("Enter distance in kilometers: "))
m=float(input("Enter distance in meters: "))
inch=float(input(("Enter length in inches: ")))
cm=float(input("Enter length in centimeters: "))
ft=float(input("Enter length in feet: "))
mile=float(input("Enter distance in miles: "))
#Conversions
km_to_m=km*1000
m_to_km=m/1000
inch_to_cm=inch*2.54
cm_to_inch=cm/2.54
ft_to_m=ft*0.3048
m_to_ft=m/0.3048
mile_to_km=mile*1.60934
km_to_mile=km/1.60934
#Result
print(" --- Conversion Results ---")
print(km,"kilometers =",km_to_m,"meters")
print(m,"meters =",m_to_km,"kilometers")
print(inch,"inches =",inch_to_cm,"centimeters")
print(cm,"centimeters =",cm_to_inch,"inches")
print(ft,"feet =",ft_to_m,"meters")
print(m,"meters =",m_to_ft,"feet")
print(mile,"miles =",mile_to_km,"kilometers")
print(km,"kilometers =",km_to_mile,"miles")