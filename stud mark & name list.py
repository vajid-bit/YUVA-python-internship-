name=["shan","rahul","sonali","priya","vajid","keerti","rakesh","anirudh","meena","manoj"]
mark=[64,75,64,90,98,70,58,83,89,79]

total=0
highest=mark[0]
lowest=mark[0]
topper=name[0]
lowestscorer=name[0]
count=0

for i in mark:
  total=total+i
average =total/len(mark)

for i in range(0,len(mark)):
  if mark[i] > highest:
    highest = mark[i]
    topper=name[i]
  if mark[i] < lowest :
    lowest=mark[i]
    lowestscorer=name[i]

for i in range(len(mark)):

  if mark[i]>average:
   count+=1

print("Topper:",topper,"=",highest)
print("lowest scorer",lowestscorer,"=",lowest)
print("average marks :",average)
print("students scored above average :",count)
