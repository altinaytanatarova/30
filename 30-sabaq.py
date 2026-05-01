ozgeriwshi = '8a'

print (type(ozgeriwshi))

#int 1233465
#str 'salem'
#float 3.4


bool (True,False)
# list [1  'Hello' 2.57 True False]
dict ('key' 'value')   

# SHartli bayanatlar (if else elif)
# Logikaliq operatorlar (and or not)

# if - eger shart duris bolsa isleytugin operator True
# elif - (basqa shart) basqa shart duris bolganda isleytugin shartli operator
# else - joqaridagi shartlerdin birewida duris bolmasa isleytugin operator

jasi = 18
if jasi >= 18:
    print('siz balagat jasina jetkensiz')

    # if ham else bayanatlari

    jas = 16
    if jas >=18:
        print('siz balagat jasina jetkensiz')
    else:
        print('siz balagat jasina jetpegensiz')

        # if elif else bayanatlari

        baha = 4
        if baha == 5:
            print('Maladec')
        elif baha == 4:
            print('jaqsi')
        elif baha == 3:
            print('qaniqarli')
        else:
            print('qaniqarsiz')