def hisobla_bmi(boy, vazn):
    bmi = vazn / (boy ** 2)
    return bmi

boy = float(input("Bo'y (m): "))
vazn = float(input("Vazn (kg): "))

bmi = hisobla_bmi(boy, vazn)

if bmi < 18.5:
    print("Kam vaznli")
elif bmi < 25:
    print("Normal vazn")
elif bmi < 30:
    print("Balland vazn")
else:
    print("O'rtacha og'ir vazn")
```

```python
def hisobla_bmi(boy, vazn):
    bmi = vazn / (boy ** 2)
    return bmi

boy = float(input("Bo'y (m): "))
vazn = float(input("Vazn (kg): "))

bmi = hisobla_bmi(boy, vazn)

print(f"BMI: {bmi:.2f}")
if bmi < 18.5:
    print("Kam vaznli")
elif bmi < 25:
    print("Normal vazn")
elif bmi < 30:
    print("Balland vazn")
else:
    print("O'rtacha og'ir vazn")
