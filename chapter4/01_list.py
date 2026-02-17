# list is the place where you can put set of data at place , you have to use [] for this   
friends = ["shashi", "iitianBoy" ,"sweaterking","Anupamlord" , 5.8786 , True , False , 9 , "Raghav"  ]
# it is also mutable (you can actually change data if you want)
# it can hold all type of the data possible there is 
friends.remove("Anupamlord")
friends.append("ravi")
print(friends) 
print(friends[:5]) #you can do slicing here too
friends[3]  = "golgappa"
print(friends)
# you have to add print before doing slicing , cause it actually returns value 
# hence list is mutuable 