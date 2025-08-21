

import numpy as np
import pandas as pd
from flask import Flask,request,render_template
import joblib
app = Flask(__name__)
model = joblib.load("Marks_predict .pkl")
df = pd.DataFrame()
@app.route('/')

def home():
    return render_template('index.html')
@app.route('/predict',methods=['post'])
def predict():
    global df
    input1 = [int (x) for x in request.form.values()]
    nextinput = np.array(input1)
    if input1[0] <= 0 or input1[0] > 12:
        return render_template('index.html',prediction_text='please enter a valid hour 0-12')
    output = model.predict([nextinput])[0][0].round(2)
    df= pd.concat([df,pd.DataFrame({'student hours':input1,'predict output':[output]})],ignore_index= True)
    print(df)
    df.to_csv('student.csv')
    return render_template('index.html', prediction_text='you get [{}%] marks,when you study [{}] hours/day'.format(output,int(nextinput[0])))
if __name__=="__main__":
    app.run()