stuDetails=('Niall', 89)

adress = ('97', 'Jasmijnlaan', 'Amstelveen', 'Netherlands', '1887GD')

for i in adress:
    print (i)

houseno, streetname, city, country, postcode = adress

print()
print('houseno : '
, houseno)
print('streetname : ' , streetname)
print(city)
print(country)
print(postcode)

my_tuple = 3,4.6,"dog"
print(my_tuple)

n_tuple = ("mouse",[8,4,6],(1,2,3))
print(n_tuple[0][3])
print(n_tuple[1][1])

my_tuple = ('p','r','o','g','r','a','m','i','z')
print(my_tuple[1:4])
print(my_tuple[:-7])