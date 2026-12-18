#%%

import pandas as pd
from dataclasses import dataclass 
import numpy as np
#%%

#shape=HyroGeo.("chose shape")(*paramtres)
#create a shape.method and attr
#shape.info()
#shape.solve("data") surface
#give me missing data


#%%
@dataclass 
class Father:
    @staticmethod
    def internal_check(value):
        if np.isnan(value) or value == None or value <=0:
            return False
        return True
        
    def shape_check(self,shapes:dict):
        for shape_type,shape_attribute in shapes.items():
            print(f"{shape_type}:{shape_attribute}")

    #def shapes_check(value)
     #   if 
    
        


    
@dataclass
class Triangle(Father):
    height:float = np.nan
    slope_m:float = np.nan
     
    def surface(self):
        surface=self.slope_m*(self.height**2)
        return surface
        
    def wet_perimeter(self):
        wet_perimeter=(2*self.height)*np.sqrt(1+(self.slope_m**2))
        return wet_perimeter
    def rayon_hydraulic(self):
        rayon_hydraulic=self.surface()/self.wet_perimeter()
        return rayon_hydraulic
    
    def info(self):
        data_dict={"Triangle":[self.height,self.slope_m,self.surface(),self.wet_perimeter(),self.rayon_hydraulic()]}
        index_list=["height","slope_m","surface","wet_perimeter","rayon_hydraulic"]
        Table= pd.DataFrame(data=data_dict,index=index_list)             
        return Table
    
    def formula_map(self):
        

            return True

    def attrubute_handler(self,):
        pass

    def solver_engine(self,paramters:dict):
        for paramters_key,paramters_value in paramters.items():
            if self.internal_check(paramters_value):
                print(f"{paramters_key}:{paramters_value}")
        pass



    


#%%
@dataclass()
class HyroGeo:
    #shape={"rectangle":Rectangle,"triangle":Triangle}
    @staticmethod
    def calculator(shape: str):           
        return True


    @staticmethod
    def solver(  shape: str,
                height: float = np.nan, 
                slope_m: float = np.nan,
                surface: float = np.nan, 
                wet_perimeter: float = np.nan,
                rayon_hydraulic: float = np.nan
            ):          
        """Create a shape To solve """
        shapes={"Triangle":Triangle(height=height,slope_m=slope_m)}
        paramters={'surface': surface,
               'wet_perimeter': wet_perimeter,
               'rayon_hydraulic':rayon_hydraulic}
        shape_type=shape
        return   
#%%
