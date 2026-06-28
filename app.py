# now learn how ml model is served through fast api- kese us ml model ko users k samne serve kr skte h

#model building 2. fast api end point around ml model 3. front end se integeration

#insurance premium prediction model->annual amount= premium(ye depend on various factors)
#used by company and users(high medium or low premium different for different users)
#input features de rha h user (age weight height income_lpa smoker city occupation)
#ab hmne in input featres k upr feature engg ki age_group(using age as categorical column),bmi (using weight and height), lifestyle risk (using smoker and bmi),city_tier, income_lpa, occupation) ye sb input de rhe h

# working with toy dataset- model.pkl file bni hogi this this our ml model
#model se prediction lene k liye api endpoint likhna h - yha http method is post(used when client want to send some data to server and client chahta h ki us data ko process kre ....kayi cheeje ki ja skti h)- it is used for creating new resource, ml model ka infrence krwaya ja skta h
#client(request body send krega..ie. height, weight, etc)->(yha se sara kam api endpointk andr hoga)first validate these values then calculate different features using feature engg.-> ye features ko ml model k pass ml model predicts -> returns o/p in json format(high low medium)
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from Schema.user_input import UserInput 
from model.predict import predict_output, model, MODEL_VERSION
from Schema.prediction_response import PredictionResponse
from db_logger import log_prediction

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger("insurance_premium")

app = FastAPI()

# CORS - allows frontend (e.g. Streamlit on a different host/port) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # tighten this to specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#this is human readable        
@app.get('/')
def home():
    return {"message":"Welcome to Insurance Premium Category Prediction API"}

# this is machine redable ...ye services is endpoint pr hit kregi tbhi unke services pr shi se deploy ho paye
#jb api ko aws jesi kisi cloud platform pr host krna chahte ho wha kubernetes ya elastic loadbalancer jesi koi service use krte ho toh
#aws forces ki health check endpoint add kro ye aws ko help krta h ye batane me ki api live h aur kaam kr rhi h
@app.get('/health')#health check api me model version bhi dikhate h after loading the ml model
def health_check():
    return {
        "status":"ok",
        "version" : MODEL_VERSION,
        "MODEL_loaded": model is not None
        } 
#prediction response bolkr jo pydantic model banaya h uske through hi response validate hoga fir hi response aage jayega aur o/p me result show hoga
#ye wo endpoint h kya client request bhejega jo use ml model se prediction chahiye        
@app.post('/predict', response_model=PredictionResponse)#response_model se hm ye batate h ki jo response jayega wo PredictionResponse pydantic model k format me hoga
def predict_premium(data: UserInput):#request body se jo data ayega wo pydantic model k pass chala jayega fir validated aur fir data waps mil jayega

    # to pass 1 row ka data
    #data is pydantic object
    user_input = {
        'bmi':data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier' : data.city_tier,
        'income_lpa' : data.income_lpa,
        'occupation' : data.occupation
    }
    try:
    # prediction depends on external file ki working pe toh use try catch in such scenarios
        prediction = predict_output(user_input)# input milega model k predict fxn ko aur fir usese hme jo o/p milega wo ek list k format me hai therefore we get its first value 
        logger.info(f"Prediction made | input={user_input} | result={prediction['predicted_category']} | confidence={prediction['confidence']}")
        log_prediction(data.model_dump(), prediction)
        return JSONResponse(status_code=200, content= prediction)
    except Exception as e:
        logger.error(f"Prediction failed | input={user_input} | error={str(e)}")
        return JSONResponse(status_code = 500, content = str(e))

#sbhi api k liye new folder me seperate file bnayege aur model.pkl ko new foler k new folder(model) me rkhege ab model ko open krte time uska path dena hoga "model/model.pkl".... and you can also get the same env from another folder by writing pip freeze > requirements.txt in terminal and then install it in new folder(insurance premium) (jo libray use nhi kr rhe use us file me se hata skte h) taki dockerize krte time size bada na ho
#python -m venv env
#myenv\Scripts\activate   (windows)
#using pip install -r requirements.txt(to install all the libraries mentioned in requirements.txt file)

#SBKUCH EK FILE ME DAL DIYA - PYDANTIC MODEL IN DIFFERENT FILE

#hm chahte h hmara model confidence score bhi de - mtlb hm ye dikhana chahte h ki hmare model ko kya lgta h ki kya chances h low medium or high hone ka(ye cheej hm user ko dikhana chahte h)
#ye kam hm random forest ko use krke asani se de skte h as it not just gives high low medium but it also provides confidence score
#predict. py me jake changes krne hoga whi se response or output mil rha h




