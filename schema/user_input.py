from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Optional

class UserInput(BaseModel):
    id: Optional[int] = None
    Gender: Annotated[str, Field(..., description='Gender of the customer', examples=['Male', 'Female'])]
    Age: Annotated[int, Field(..., description='Age of the customer', gt=0)]
    Driving_License: Annotated[int, Field(..., description='has the customer driving licensce', examples=[1, 0])] 
    Region_Code: Annotated[float, Field(..., description='Add the region code', examples=[42., 8.])]
    Previously_Insured: Annotated[int, Field(..., description='has the cvustomer previously took the insurance', examples=[1, 0])]
    Vehicle_Age: Annotated[str, Field(..., description='age of the vehicle', examples=['< 1 Year', '1-2 Year', '> 2 Years'])]
    Vehicle_Damage: Annotated[str, Field(..., description='is vehicle damaged', examples=['Yes', 'No'])] 
    Annual_Premium: Annotated[float, Field(..., description='Annual premium of the insurace', examples=[12650, 10459])]
    Policy_Sales_Channel: Annotated[float, Field(..., description='policy sales channes', examples=[160, 26])]
    Vintage: Annotated[int, Field(..., description='vintage must be ainteger', gt=0, examples=[12, 75])]  

