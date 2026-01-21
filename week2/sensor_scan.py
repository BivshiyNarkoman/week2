distances = [12, 8, 15, 5, 20,40,60,80,90]
action = [""]* len(distances)
countt =[0,0,0]
# 0 position STOP , 1 position MOVE FORVARD , 2 position SLOW DOWN for countt
#create a list of positions
positions =["STOP","MOVE FORVARD","SLOW DOWN"]

# combine countt and positions into a dictionary



def decide_action(a):
    for i in range(len(action)):
        if a[i]== "STOP":
            countt[0]=countt[0]+1
        elif a[i]== "MOVE FORVARD":
            countt[1]=countt[1]+1
        elif a[i]=="SLOW DOWN":
            countt[2]=countt[2]+1
    print(countt)
    final = dict(zip(positions, countt))

    output = ", ".join(f"{positions}: {countt}" for positions, countt in final.items())
    print(output)



for i in range(len(distances)):

    if distances[i]< 20:
        action[i]= "STOP"
    elif distances[i] >= 50:
        action[i] = "MOVE FORVARD"
    else:
        action[i] = "SLOW DOWN"
    

    print(f'Reading {i} :  {distances[i]} CM ---->{action[i]}')
	
decide_action(action)


