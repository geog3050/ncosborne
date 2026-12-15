#Question 1: Create a script that examines a string for the occurrence of a particular letter. If the letter occurs in the text (for example, the letter Z), the string “Yes” should be printed to the Interactive Window. If the letter does not occur in the text, the string “No” should be printed.

mychar = 'z'
mystring = input('Give me a word:')
if mychar in mystr:
    print('Yes')
else: print('No')

#Question 2: Create a script that examines a list of numbers (for example, 2, 8, 64, 16, 32, 4) determines the second-largest number.

mylist = [2, 8, 64, 16, 32, 4]
mylist.sort()
print(mylist[-2])

#Question 3: Create a script that examines a list of numbers (for example, 2, 8, 64, 16, 32, 4, 16, 8) to determine whether it contains duplicates. The script should print a meaningful result, such as “The list provided contains duplicate values” or “The list provided does not contain duplicate values.” An optional addition is to remove the duplicates from the list.

mylist = [2, 8, 64, 16, 32, 4, 16, 8]
duplicate = False
for n in mylist:
    if mylist.count(n) > 1:
        duplicate = True
        break
if duplicate:
    print('The list provided contains duplicate values')
else: 
    print('The list provided does not contain duplicate values')

#Question 4: Create a script that stores monitoring site names and their water depths in a dictionary: depths = {'Creek': 1.2, 'River': 3.5, 'Pond': 0.8, 'Lake': 2.6} Ask the user to enter a site name. If the site exists in the dictionary, print its depth in a meaningful message, such as “The water depth at River is 3.5 meters.” Otherwise, print “The site was not found.” Site names should match the capitalization used in the dictionary.

depths = {'Creek': 1.2, 'River': 3.5, 'Pond': 0.8, 'Lake': 2.6}
site_name = input('Enter a site name: ')
if site_name in depths:
    print(f'The water depth at {site_name} is {depths[site_name]} meters.')
else:
    print('The site was not found.')

#Question 5:Create a script that examines a nested list of monitoring sites and their water depths in meters. Use the following example: sites = [['Creek', 1.2], ['River', 3.5], ['Pond', 0.8], ['Lake', 2.6]] The script should print the name of each site with a water depth greater than 2 meters. If no sites meet this condition, print “No sites have water depths greater than 2 meters.”

sites = [['Creek', 1.2], ['River', 3.5], ['Pond', 0.8], ['Lake', 2.6]]
found = False
for site in sites:
    if site[1] > 2:
        print(site[0])
        found = True
if not found:
    print('No sites have water depths greater than 2 meters.')