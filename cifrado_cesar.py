MAYUS_MIN, MAYUS_MAX = 65, 90
MINUS_MIN, MINUS_MAX = 97, 122

def cifrar(cadena,desplazamiento):
    desplazamiento %= 26     #No afectan valores mayores a 26, se toma como en ciclo
    cifrado = ''
    c_ord = ''
    for i in cadena:
        if i.isalpha():     #Solo caracteres A-Z a-z
            c_ord = ord(i)
            if c_ord > MAYUS_MAX: #minuscula
                if not((c_ord+desplazamiento) > MINUS_MAX):
                    cifrado += chr(c_ord+desplazamiento)
                else:
                    cifrado += chr(MINUS_MIN + (desplazamiento - (MINUS_MAX - c_ord) - 1)) #Le da la vuelva, a partid de a minus se le suma el desplazamiento
            else:   #mayus
                if not((c_ord+desplazamiento) > MAYUS_MAX):
                    cifrado += chr(c_ord+desplazamiento)
                else:
                    cifrado += chr(MAYUS_MIN + (desplazamiento - (MAYUS_MAX - c_ord) - 1))
        else:
            cifrado += i
    return cifrado
            
def descifrar(cadena,desplazamiento):
    desplazamiento %= 26
    descifrado = ''
    c_ord = ''
    for i in cadena:
        if i.isalpha():
            c_ord = ord(i)
            if c_ord > MAYUS_MAX: #minuscula
                if ((c_ord-desplazamiento) >= MINUS_MIN):
                    descifrado += chr(c_ord-desplazamiento)
                else:
                    descifrado += chr(MINUS_MAX - (desplazamiento - (c_ord - MINUS_MIN)-1)) 
            else:
                if ((c_ord-desplazamiento) >= MAYUS_MIN):
                    descifrado += chr(c_ord-desplazamiento)
                else:
                    descifrado += chr(MAYUS_MAX - (desplazamiento - (c_ord - MAYUS_MIN) -1)) 
        else:
            descifrado += i
    return descifrado

def main():
    print('1. Cifrar mensaje\n2. Descifrar mensaje')
    try:
        op = int(input("Seleccione una opcion: "))
        mensaje = input('Digite el texto: ')
        n = int(input("Digite el numero de desplazamiento: "))
        if (mensaje.replace(" ","").isalnum):
            if op==1:
                print("Su mensaje cifrado es: " + cifrar(mensaje,n))
            else:
                print("Su mensaje descifrado es: " + descifrar(mensaje,n))
        else:
            print("Ha introducido caracteres no permitidos, intente otra vez")
    except ValueError:
        print("Ha digitado una entrada no valida")

main()