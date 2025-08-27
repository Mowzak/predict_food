from flask import Flask, render_template, request, redirect, url_for, session
import random
from aithing import deci
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session management

# In-memory storage for user data (replace with DB later)
with open("userdataweb.txt",'r',encoding="UTF-8") as f:
    user_data = eval(f.read())
with open("data.txt",'r',encoding="UTF-8") as f:
    FOOD_LIST = eval(f.read())

N = 100  # Number of food selection iterations

@app.route('/')
def home():
    return '''
    <h1>Welcome!</h1>
    <a href='/signup'><button>Sign Up</button></a>
    <a href='/signin'><button>Sign In</button></a>
    '''

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        if name in user_data:
            return "Username already exists. Please use another name."
        # Initialize user session data

        with open("userdataweb.txt","r",encoding="UTF-8") as f:
            see = eval(f.read())
        try:
            see[name]={}
            
            with open("userdataweb.txt","w",encoding="UTF-8") as f:
                f.write(str(see))
            with open(r"database/sample.txt","r",encoding="UTF-8") as f:
                with open(f".\\database\\{name}.txt","w",encoding="UTF-8") as g:
                    g.write(f.read())

        except Exception as e:
            print(e)
            return "this name already exist try again"
        session['name'] = name
        session['progress'] = 0
        session['preferences'] = []
        return redirect(url_for('select_food'))

    return '''
    <h2>Sign Up</h2>
    <form method='POST'>
        Enter your name: <input type='text' name='name' required>
        <button type='submit'>Start</button>
    </form>
    '''

@app.route('/select_food', methods=['GET', 'POST'])
def select_food():
    if 'name' not in session:
        return redirect(url_for('signup'))

    name = session['name']
    progress = session['progress']

    if progress >= N:
        # Save the preferences permanently
        user_data[name] = session['preferences']
        return redirect(url_for('show_pp'))

    # Generate two random food choices
    
    with open(f"database/{name}.txt","r",encoding="UTF-8") as f:
        dic = eval(f.read())

    if request.method == 'POST':
        q= eval(request.form['food'])
        chosen_food = eval(request.form['food'])[0]
        foods = eval(eval(request.form['food'])[1])
        c = list((FOOD_LIST.keys()))[list(FOOD_LIST.values()).index(chosen_food)]


        try:
            try:
                dic[dic.index([foods[0],foods[1],-1])]=[foods[0],foods[1],foods.index(c)]
            except:
                dic[dic.index([foods[1],foods[0],-1])]=[foods[1],foods[0],foods.index(c)]
        except:
            pass
        dic = deci(dic)
        with open(f".\\database\\{name}.txt","w",encoding="UTF-8") as f:
            f.write(str(dic[0]))

        session['preferences'].append(c)
        session['progress'] += 1
        return redirect(url_for('select_food'))
    
    true=True
    while true:
        a = random.randint(1001,1001+len(FOOD_LIST)+1)
        b = random.randint(1001,1001+len(FOOD_LIST)+1)
        if a==b:
            continue
        for i in dic:
            if (a in i) and (b in i):
                    if i[2]==-1:
                        food1, food2 = FOOD_LIST[a],FOOD_LIST[b]
                        true=False
                        break


    foods = [a,b]

    return f'''
    <h2>Choose Your Preferred Food ({progress + 1}/{N})</h2>
    <form method='POST'>
        <button name='food' value='["{food1}" , "{foods}"]'>{food1}</button>
        <button name='food' value='["{food2}" , "{foods}"]'>{food2}</button>
    </form>
    '''

@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        name = request.form['name']
        if name in user_data:
            session['name'] = name
            return redirect(url_for('show_pp'))
        return "User not found. Please sign up first."

    return '''
    <h2>Sign In</h2>
    <form method='POST'>
        Enter your name: <input type='text' name='name' required>
        <button type='submit'>Sign In</button>
    </form>
    '''

@app.route('/show_pp',)
def show_pp():
    name = session["name"]
    if 'name' not in session:
        return redirect(url_for('signin'))
    with open(f".\\database\\{name}.txt","r",encoding="UTF-8") as f:
        stroge = eval(f.read())
    decval=deci(stroge)
    stroge =decval[0]
    while True:
        food1, food2 = random.sample(list(FOOD_LIST.values()), 2)
        if (food1!=food2):
            break

    foods = [list((FOOD_LIST.keys()))[list(FOOD_LIST.values()).index(food1)],list((FOOD_LIST.keys()))[list(FOOD_LIST.values()).index(food2)]]
    for i in stroge:
        if (foods[0] in i) and (foods[1] in i):
            return f"""
                        <h2>{food1}, {food2}</h2>

                        <p>{    FOOD_LIST[i[i[2]]]}<p>

                        <P>{decval[1]}<P>
                        <p>********************************************************<p>
                        <P>{stroge}<P>
                    """
        
    return f"""{food1}, {food2}
            {stroge}
            """


if __name__ == '__main__':
    app.run(debug=True)
