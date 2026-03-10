#1. Age classification
    #[child = <13], teen [13-19], adult [20-59], senior[60+]

x = int(input('Provide the age : '))

if (x < 13):
    print('Child')

elif (13 <= x <= 19):
    print('Teen')

elif (20 <= x <= 59):
    print('Adult')

else:
    print('Senior')


#1. Age classification [without limit]
    #[child = <13], teen [13-19], adult [20-59], senior[60+]

age = int(input('Umra bataiye prabhu : '))
if age < 13:
    print('Child')

elif age < 20:
    print('Teen')

elif age < 60:
    print('Adult')

else:
    print('Senior')
#python is an interpreted language which means it interprets line by line, not whole code at one like C


#-----------------------------------------------


#2. Ticket price
    #$12 for >= 18, $8  for child, $2 discount for everyone on wednesday

age = int(input('What\'s ur age? : '))
day = input('Which day r u planning to watch movie?  : ')
price = 12 if (age >= 18) else 8

if day == ('Wednesday' or 'Budhwaar') :
    price -= 2

print('Your ticket price is : $', price)


#-----------------------------------------------


#3. Grade Calculator
#     #A(90-100) - B(80-89) - C(70-79) - D(60-69) - F(Below 60)

grade = int(input('Enter your Grade : '))
if grade > 100:
    print('Bhai 100 tk hi daal.')
    exit()                                      #used to end the execution

if grade >= 90:
    print('A')
elif grade >= 80:
    print('B')
elif grade >= 70:
    print('C')
elif grade >= 60:
    print('D')
else :
    print('Tmse na ho payega.')

#4. Ripeness Checker
    #Banana = Yellow-Riped, Green-Unripe, Brown-Overripped

fruit_name = input('Write fruit\'s name in english : ').lower()
if fruit_name != 'banana':
    print('Error : Wrong Fruit.')
    exit()

fruit_color = input('Enter the Banana\'s color : ').lower()
if fruit_color == 'yellow':
    print('The Banana is Ripped.')

elif fruit_color == 'green':
    print('The Banana is Unripe.')

elif fruit_color == 'brown':
    print('The Banana is Overripped.')

else :
    print('Enter a valid color. (Yellow/Green/Brown)')


#-----------------------------------------------


#5. Weather Based Activity Suggestion.
    #Sunny-go for a walk, Rainy-read a book, Snowy-build a snowman

weather = input('Enter the weather : ').lower()
activity = {
    'sunny' : 'go for a walk',
    'rainy' : 'read a book',
    'snowy' : 'build a snowman'
}

if weather in activity:
    print(activity[weather])
else :
    print('Enter a valid weather type.(Sunny\Rainy\Snowy)')
