age = 25
print(f"my age is {age}")
friends=["zahra","fatima","alishba","isbha","maroosha","hafsa","maheen"]
print(f"my friends are {friends}")
friends[0]
print(f"my best friend is {friends[0]}") 
friends[-3]
print(f"my 3rd last friend is {friends[-3]}")
friends[2]="aisha"
print(f"my 3rd friend is now {friends[2]}") 
print(f"my friends are {friends}")
friends.append("sana")
print(f"my friends after adding one more friend are {friends}")
friends.remove("hafsa")
print(f"my friends after removing one friend are {friends}")
# sorting means arranging in order
friends.sort()
print(f"my friends after sorting are {friends}")
# reversing means arranging in reverse order
friends.reverse()
print(f"my friends after reversing are {friends}")
# removing last item from the list
friends.pop()
print(f"my friends after removing the last friend are {friends}")
string1="zahra afzaal"
string1[-1]
print(f"the string is {string1[-1]}")
string1[3:6]
print(f"the string is {string1[3:6]}")
tuple1=("zahra","fatima","alishba","isbha","maroosha","hafsa","maheen")
list1=list(tuple1)
list1.sort()
tuple1=tuple(list1)
print(f"my tuple is {tuple1}")

list3=list(tuple1)
list3.reverse()
tuple1=tuple(list3)
print(f"my tuple is {tuple1}")
for x in tuple1:
    print(f"the item is {x}")
print (f"the length of tuple is {len(tuple1)}")
set1={"zahra","fatima","alishba","isbha","maroosha","hafsa","maheen"}
set1.add("sana")
print(f"my set after adding one more friend is {set1}")
# it is because set are immutable
 #set1.sort()
 #print(f"my set after sorting is {set1}")
set1.clear()
print(f"my set after removing one friend is {set1}")
print(f"the length of set is {len(set1)}")
