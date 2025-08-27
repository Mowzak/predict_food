import random

with open("data.txt","r",encoding="UTF-8") as j:
        data = eval(j.read())

c = 1000+len(data)

global stroge
with open("stroge.txt","r") as f:
        stroge = eval(f.read())

def save(stroge):
    
    with open("stroge.txt","w") as f:
     
        f.write(str(stroge))
    with open("stroge.txt","r") as f:
        stroge = eval(f.read())


save(stroge)

def ask():
    counter=0
    while(counter<20):
        a = random.randint(1001,c+1)
        b = random.randint(1001,c+1)
        if a==b:
             continue
        for i in stroge:
            if (a in i) and (b in i):
                    if i[2]==-1:
                        counter+=1
                        print(data[a][::-1])
                        print(data[b][::-1])
                        try:
                            vorodi = int(input())-1
                        except:
                             print("ERROR")
                             continue
                             
                        if vorodi==0:
                            i[2]=i.index(a)
                        elif vorodi==1:
                            i[2]=i.index(b)
                             

    save(stroge)

def con(addad,i,j):
    a = i[i[2]]
    b = j[j[2]]
    g1= a==addad
    g2 = b==addad
    if g1 or g2 and not (g1 and g2):
        if g1:
              return b,i[int(not bool(i[2]))]
        elif g2:
              return a,j[int(not bool(j[2]))]
    return "",""

    
def deci(stroge,count=0):
    lst = []
    count =0
    for i in stroge:
        if i[2]==0 or i[2]==1:
              
            lst.append(i)

    true = True
    for k in range(len(lst)):
        for l in range(k,len(lst)):
             
            i=lst[k]
            j=lst[l]

            if i==j:
                continue

            if i[0] in j:
                res,poch = con(i[0],i,j)
                true = 1
            elif i[1] in j:
                res,poch =con(i[1],i,j)
                true=1

            if true:
                try:
                    
                    try:
                        # stroge[stroge.index([res,poch,-1])]
                        # print([res,poch,0])
                        stroge[stroge.index([res,poch,-1])] = [res,poch,0]
                        count+=1
                    except ValueError:
                        
                        # stroge[stroge.index([poch,res,-1])] 
                        # print([poch,res,1])
                        stroge[stroge.index([poch,res,-1])] = [poch,res,1]
                        count+=1
                        
                except:
                    pass

                true =0
    
    if count==0:
         return stroge,count
    count+=deci(stroge)[1]

    return stroge,count

def probability(stroge,name):
    lst = {i:0 for i in range(1001,stroge[-1][1]+1)}



    for i in lst:
        counter=0
        for j in stroge:
            if((i in j) and j[2]!=-1):
                counter+=1

                if j[j[2]]==i:
                    lst[i]=lst[i]+1

        try:
            lst[i] = lst[i]/counter
        except  ZeroDivisionError:
             lst[i] = 0.00001
    with open(f".\\probability_database\\{name}.txt","w") as f:
         f.write(str(lst))