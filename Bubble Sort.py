
#Bubble Sort

List1 = [6,3,5,4,7,8,1,9,2]        #
value1= List1[0]
value2= List1[1]
ordered = False
loopnum = 0
while ordered == False:
    for i in range(len(List1)-1):
        value1 = List1[i]
        value2 = List1[i+1]
        if value1 > value2:
            List1[i] = value2
            List1[i+1] = value1
        elif value2 > value1:
            pass
        elif value2 == value1:
            pass
        else:
            pass
    loopnum = loopnum + 1
    if loopnum == 100:
        ordered = True
    else:

        pass
