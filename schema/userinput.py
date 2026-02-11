from pydantic import BaseModel, Field 
from typing import Annotated , Literal


class uservalidate(BaseModel):
     Age: Annotated[int, Field(...,gt=0,detail = 'enter the age of patient')]
     Salt_Intake: Annotated[float, Field(..., gt =0 ,description = 'enter the salt intake of patient')]
     Stress_Score: Annotated[int, Field(...,gt=0, lt =10, description = 'enter the stress score of patient')]
     BP_History	: Annotated[Literal['Normal', 'Hypertension', 'Prehypertension'], Field(..., description = 'enter the BP history of patient')]
     Sleep_Duration: Annotated[float, Field(...,gt=0, description = 'enter the sleep durartion of patient')]
     BMI: Annotated[float, Field(...,gt=0, description = 'enter the BMI of patient')]
     Medication:  Annotated[Literal[ 'ACE Inhibitor', 'Other', 'Beta Blocker', 'Diuretic'], Field(..., description = 'enter the medication use of patient')]
     Family_History: Annotated[Literal['Yes', 'No'], Field(... , description = 'enter the family history of patient')]
     Exercise_Level: Annotated[Literal['Low', 'Moderate', 'High'], Field(..., description = 'enter the Exercise Level of patient')]
     Smoking_Status: Annotated[Literal['Non-Smoker', 'Smoker'], Field(..., description = 'enter the smoking status of patient')] 