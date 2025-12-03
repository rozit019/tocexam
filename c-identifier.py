import re

keywords = {
    'auto','break','case','char','const','continue','default','do','double','else',
    'enum','extern','float','for','goto','if','inline','int','long','register',
    'restrict','return','short','signed','sizeof','static','struct','switch',
    'typedef','union','unsigned','void','volatile','while','_Bool','_Complex','_Imaginary'
}

def is_identifier(s):
    return re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', s) and s not in keywords

print("\n1. Check C identifier\n2. Check C keyword\n3. Exit")
while True:
    c = input("Enter Choice: ")
    if c == '1':
        s = input("Enter string: ")
        print("Valid identifier." if is_identifier(s) else "Invalid identifier.")
    elif c == '2':
        s = input("Enter string: ")
        print("It is a C keyword." if s in keywords else "Not a C keyword.")
    elif c == '3':
        break
    else:
        print("Invalid choice.")
