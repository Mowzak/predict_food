
import requests
import os
from bs4 import BeautifulSoup
from aithing import probability
 
session = requests.Session()


def updatealldatabase():
    for file in os.listdir(".\database"):
 
        if file.endswith(".txt"):
            readfile = eval(open(f".\database\{file}").read())
            sample = eval(open(f".\database\sample.txt").read())
            for i in readfile:
                if [i[0],i[1],-1] in sample:
                    sample[sample.index([i[0],i[1],-1])] = i
            with open(f".\database\{file}",'w') as f:
                f.write(str(sample))
def login():
    get_url = "https://dining2.ut.ac.ir"
    post_url = "https://sso1.ut.ac.ir/ApiContainer.SSO.RCL1/Account/login"
    response = session.get(get_url)

    soup = BeautifulSoup(response.text, 'html.parser')
    re_ve = soup.find('input', {'name': '__RequestVerificationToken'})['value']

    re_u = (soup.find('input', {'name': 'ReturnUrl'}))['value']

    ###
    ### here set user and password
    ###
    ###
    post_data = {
        "ReturnUrl": re_u,
        "captcha": "",
        "Username": "",
        "Password": "",
        "RememberLogin": "true",
        "button": "login",
        '__RequestVerificationToken': re_ve,
    }


    response = session.post(post_url, data=post_data)
    if response.ok:
        print("Login successful!")
    else:
        print("Login failed.")


def getreslist():
    url = "https://dining2.ut.ac.ir/Reserves"
    response = session.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    val = soup.find(attrs={"name":'PersonGroup'})

    options = val.find_all("option")

    option_list = [(option["value"], option.text) for option in options]
    # [('64', 'خوابگاه سطح شهر-رودکی(قدس 2) '), ('124', 'دانشکده کاسپین-پردیس فنی'), ('148', 'دانشکده فنی1-16 آذر(برادران)'), ('154', 'دانشکده فنی2-امیرآباد(برادران)'), ('240', 'سلف مهمان')]
    print(option_list)
    js = {}
    for i in option_list:

        num = int(i[0])
        data = {
        'personGroupId': num,
    }

        response = session.post(
        'https://dining2.ut.ac.ir/Reserves/GetRestaurantByPersonGroup',
        data=data,)
        js[i] = response.json()

    return js
# [{'id': 132, 'value': 'خوابگاه سطح شهر- توزیع حسابی- صبحانه آنلاین', 'value2': None, 'HasError': False}, {'id': 139, 'value': 'خوابگاه سطح شهر- توزیع عروجی- صبحانه آنلاین', 'value2': None, 'HasError': False}, {'id': 46, 'value': 'سطح شهر-رودکی-قدس 2 ', 'value2': None, 'HasError': False}]
    # print(response.json())
    # num_id = int(input())
    num_id =  46
def readfoodfrompage(num,num_id): 
    data = {
        'personGroupId': num,
        'restId': num_id,
        'isKiosk': 'false',
    }
    links = ("https://dining2.ut.ac.ir/Reserves/GetNextReservePage",
    "https://dining2.ut.ac.ir/Reserves/GetPreReservePage",
    "https://dining2.ut.ac.ir/Reserves/GetReservePage",)
    plain = ""
    with open("request_data.txt",'w',encoding="UTF-8") as f:
        for i in links:
            print(i)
            response = session.post(i, data=data)
            f.write(response.text+"\n")
            f.write("****")    

def writefood():
    with open("request_data.txt",'r',encoding="UTF-8") as f:
        text = f.read()
    text = BeautifulSoup(text,'html.parser')
    lab = text.find_all(attrs={"class":"reserveFoodCheckBox"})


    with open("data.txt","r",encoding="UTF-8") as j:
        data = eval(j.read())

    val = list(data.values())
    data = {1001+i:val[i] for i in range(len(val))}
    try:

        count = list(data)[-1]
    except:
        count=1000
    for i in range(len(lab)):
        fod = lab[i].text
        fod = fod.split("+")[0]
        fod = fod.replace("  ","")
        fod =fod.replace("\n","")
        if not(fod in val) and fod!="":
            count+=1
            print(fod, "omad")
            data[count]= fod

    with open('data.txt', 'w',encoding="UTF-8") as f:
        f.write(str(data))


    c = 1000+len(data)
    with open(r"./database/sample.txt",'r') as f:
            stroge = eval(f.read())

    sample_list = []
    if not (stroge[-1][0]==c):
        for i in range(1001,c+1):
                for j in range(i,c+1):                        
                    sample_list.append([i,j,-1])


        with open(r"./database/sample.txt",'w') as f:
            f.write(str(sample_list))
        print("sample file updated.")

    updatealldatabase()
    print("all database user updated")



def post_food(num,num_id,ffor):
    dataid = [
        ffor
    ]
    # check => tfco1pco0options|
    
    # uncheck => ffco1pco1options|
    for i in range(len(dataid)):
        dataid[i] = dataid[i]+"tfco1pco0options|"
        data = {
        "DataId[]": dataid[i],
        "type": "Index",
        "personGroupId": num,
        "restId": num_id,
        "firstEWalletId": "1"
    }
        response = session.post('https://dining2.ut.ac.ir/Reserves/Index', data=data)
        # print(response.text)
        print(response.json)
        print("*"*100)
    # print(response.text)


def reserve(num,num_id,user,page=1):
    foods = []
    with open("data.txt","r",encoding="UTF-8") as j:
        try:
            data = eval(j.read())

        except:
            print("error")
            exit()

    val =list(data.values())
    key =list(data.keys())
    data = {
        'personGroupId': num,
        'restId': num_id,
        'isKiosk': 'false',
    }
    links = (
    "https://dining2.ut.ac.ir/Reserves/GetReservePage",
    "https://dining2.ut.ac.ir/Reserves/GetNextReservePage",
    )

    response = session.post(links[page], data=data)
    response = session.post(links[page], data=data)
    text =response.text
    
    text = BeautifulSoup(text,'html.parser')
    options = text.find_all(attrs={"class":"reserveFoodCheckBox"})
    for i in range(len(options)):
        fod = options[i].text
        fod = fod.split("+")[0]
        fod = fod.replace("  ","")
        fod =fod.replace("\n","")
        fod =fod.replace("\r","")
        if(fod!=""):
            # print(fod in val)
            
            foodnum = key[val.index(fod)]
            
            if not([foodnum,options[i]["for"]] in foods):

                foods.append([foodnum,options[i]["for"]])





    with open(f"database/{user}.txt",'r',encoding="UTF-8") as f:
        userdata = f.read()
    probability(eval(userdata),user)

    for i in range(0,len(foods),2):
        l  = [foods[i],foods[i+1]]
        l = sorted(l,key = lambda x:x[0])
        if str([l[0][0],l[1][0],0]) in userdata:
            post_food(num,num_id,l[0][1])
        
        elif str([l[0][0],l[1][0],1]) in userdata:
            post_food(num,num_id,l[1][1])
        else:
            probability(eval(userdata),user)
        with open(f".\\probability_database\\{user}.txt","r") as f:
            prob = eval(f.read())        
        if(prob[l[0][0]]>prob[l[1][0]]):
            post_food(num,num_id,l[0][1])
        else:
            post_food(num,num_id,l[1][1])


login()
# print(getreslist())
# exit()
readfoodfrompage(64,46)
writefood()

reserve(64,46,"aghamahdi",1)