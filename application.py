import pickle
from flask import Flask,request,render_template

application = Flask(__name__)
app=application

## import ridge regressor and standard scaler pickle
## Used trained RRM and the scaler using pickle-don't need to retrain model everytime.
ridge_model=pickle.load(open('models/ridge.pkl','rb'))
scaler=pickle.load(open('models/scaler.pkl','rb'))

# Renders homepage
@app.route("/")
def index():
    return render_template("home.html")

# Handle input from the form
@app.route('/predictdata',methods=['GET','POST'])

# Collect users input
def predict_datapoint():
    if request.method=="POST":
            try:
                Temperature=float(request.form.get('Temperature') or 0)
                RH = float(request.form.get('RH')or 0)
                Ws = float(request.form.get('Ws')or 0)
                Rain = float(request.form.get('Rain')or 0)
                FFMC= float(request.form.get('FFMC')or 0)
                DMC = float(request.form.get('DMC')or 0)
                ISI = float(request.form.get('ISI')or 0)
                Classes = float(request.form.get('Classes')or 0)
                Region = float(request.form.get('Region')or 0) 

                # Before prediction, scaled input data using StandardScaler
                new_data_scaled=scaler.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
                result=ridge_model.predict(new_data_scaled)

                return render_template('home.html',results=round(result[0],2))
                                       
            except:
                 return "Invalid Input"
        
    else:
                return render_template('home.html')

if __name__ == "__main__":
            app.run(host='0.0.0.0')