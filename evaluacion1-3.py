numacl = int (input("Cual es el numero de IPV4 acl? "))
if numacl >= 1 and numacl <= 99:
    print("Este es una ACL IPV4 Estandar")

elif numacl >=100 and numacl <= 199:
    print("Este es una ACL IPV4 Extendida")
else:
   print("Esta ACL IPV4 no es extendida o estandar")