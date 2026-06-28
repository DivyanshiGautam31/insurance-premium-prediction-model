from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities

# pydantic model to validate incoming data
class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description = 'Age of the user')]
    weight:Annotated[float, Field(..., gt=20, lt=300, description = 'weight of the user in kg')]
    height:Annotated[float, Field(..., gt=0.5, lt=2.5,description = 'height of the user in meters')]
    income_lpa:Annotated[float, Field(..., gt=0, lt=1000, description = 'Annual income of the user in lpa')]
    smoker:Annotated[bool, Field(..., description = 'is user a user')]
    city:Annotated[str, Field(..., description = 'The city that the user belongs to')]
    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job','business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the user')]
    
    # in the process of improving code quailty we will use field validator to validate a field if it follows some contraints or not
    @field_validator('city')#city ko title case me convert kr dega(kyunki jb bhi hm title case me nhi de rhe the wo apne ap use tier 3 city consider kr rha tha)
    @classmethod
    def normalize_city(cls,v:str)-> str:
        return v.strip().title()
    

    # to make new features use computed fields
    @computed_field
    @property
    def bmi(self)->float:
        bmi= round(self.weight/(self.height**2),2)
        return bmi
    
    #lifestyle_risk-> borrow logic from github model.ipynb file
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30:
            return 'high'
        elif self.smoker or self.bmi>27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self)->str:
        if self.age<25:
            return "young"
        elif self.age<45:
            return "adult"
        elif self.age<60:
            return "middle aged"
        else:
            return "senior"
        
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3