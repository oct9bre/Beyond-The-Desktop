#%%
import pandas as pd
from dataclasses import dataclass 
import numpy as np

#%%
@dataclass
class Valid:
    @staticmethod
    def check(value):
        try:
            if not np.isnan(value) and value <= 0:
                raise ValueError("Error: {value} must be positive")
        except ValueError:
            return False
        return True
    
@dataclass
class Rectangle(Valid):
    height:float = np.nan
    base:float = np.nan
    # check impossible values
    def surface(self):
        surface=self.base*self.height
        return surface
    
    def wet_perimeter(self):
        wet_perimeter=self.base + (2*self.height)
        return wet_perimeter
    
    def rayon_hydraulic(self):
        P=self.wet_perimeter()
        if P == 0:raise ValueError("Wetted perimeter is zero — invalid section!")
        rayon_hydraulic=self.surface()/self.wet_perimeter()
        return rayon_hydraulic
    
    def info(self):
            data_dict={"Rectangle":[self.height,self.base,self.surface(),self.wet_perimeter(),self.rayon_hydraulic()]}
            index_list=["height","base","surface","wet_perimeter","rayon_hydraulic"]
            Table= pd.DataFrame(data=data_dict,index=index_list)             
            return Table

#%%
@dataclass
class Triangle:
    height:float = np.nan
    base:float = 0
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
        data_dict={"Triangle":[self.height,self.base,self.slope_m,self.surface(),self.wet_perimeter(),self.rayon_hydraulic()]}
        index_list=["height","base","slope_m","surface","wet_perimeter","rayon_hydraulic"]
        Table= pd.DataFrame(data=data_dict,index=index_list)             
        return Table
    
@dataclass
class Trapezoid:
    height:float = np.nan
    base:float = np.nan
    slope_m:float = np.nan
     
    def surface(self):        
        surface=(self.base*self.height)+(self.slope_m*(self.height**2))
        return surface
        
    def wet_perimeter(self):
        wet_perimeter=self.base + (2 * self.height * np.sqrt(1 + self.slope_m**2))
        return wet_perimeter
       
    def rayon_hydraulic(self):
        rayon_hydraulic=self.surface()/self.wet_perimeter()
        return rayon_hydraulic

    def info(self):
        data_dict={"Trapezoid":[self.height,self.base,self.slope_m,self.surface(),self.wet_perimeter(),self.rayon_hydraulic()]}
        index_list=["height","base","slope_m","surface","wet_perimeter","rayon_hydraulic"]
        Table= pd.DataFrame(data=data_dict,index=index_list)             
        return Table

@dataclass()
class HyroGeo:
    @staticmethod
    def rectangle(base: float, height: float):
        """Create a Rectangle shape """
        return Rectangle(base=base, height=height)
    
    @staticmethod
    def triangle(base: float, height: float,slope_m:float=np.nan):
        """Create a Triangle shape """
        return Triangle(base=base, height=height,slope_m=slope_m)
    
    @staticmethod
    def trapezoid(base: float, height: float,slope_m:float=np.nan):
        """Create a Trapezoid shape """
        return Trapezoid(base=base, height=height, slope_m=slope_m)
    


        




