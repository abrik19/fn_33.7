tel = input('Telefon: ')
if tel.startswith('+998') and tel[4:].isdigit():
    print("Telefon raqami togri")
else:
    print("Telefon raqami notogri")