def celsius_to_fahrenheit(temp):
    f = temp * 9/5 + 32
    print(f"{temp}'C = {f}'F")


def fahrenheit_to_celsius(temp):
    c = (temp - 32) * 5/9
    print(f"{temp}'F = {c}'C")

def celsius_to_kelvin(temp):
    k = temp + 273.15
    print(f"{temp}'C = {k}'K")

def kelvin_to_celsius(temp):
    c = temp - 273.15
    print(f"{temp}'K = {c}'C")

print("""=========Temprature Converter========
         1. Celsius to Fahrenheit
         2. Fahrenheit to Celsius
         3. Celsius to Kelvin
         4. Kelvin to Celsius""")

conversion = input("Choose conversion (1-4): ")
while True :    
    if conversion.isdigit():
        conversion = int(conversion)
        if conversion > 0 and conversion <= 4:
            temp = input("Enter temperature: ")
            if temp.isdigit() :
                temp = int(temp)
                if conversion == 1 :
                    celsius_to_fahrenheit(temp)
                    
                if conversion == 2 :
                    fahrenheit_to_celsius(temp)
                    
                if conversion == 3 :
                    celsius_to_kelvin(temp)
                    
                if conversion == 4 :
                    kelvin_to_celsius(temp)
    break
    



