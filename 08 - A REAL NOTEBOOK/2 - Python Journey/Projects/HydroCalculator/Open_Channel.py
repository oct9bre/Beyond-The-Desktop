#%%
#============================================================================
#                                 LIBRARYS
#============================================================================

import pandas as pd
from dataclasses import dataclass
import numpy as np
from pint import UnitRegistry
ureg=UnitRegistry()
#============================================================================
#                                 FORMULAS
#============================================================================
def manning(I,n,RH,A) -> float:
    Q=((np.sqrt(I)/ n) * (RH ** (2 / 3)) * A)
    return Q 

#============================================================================
#                               MAIN - CLASS
#============================================================================

@dataclass
class BaseShape:
    """Create a Channel shape based on the argument

    Raises:
        ValueError: Negtaive Values
  
    Returns:
        _type_: Shape Object
    """
    height: float = np.nan

    def __post_init__(self):
        for field_name,field_value in self.__dict__.items():
            if not np.isnan(field_value) and field_value <= 0 :
                raise ValueError(f"Error: Invalid Input -> {field_name}: {field_value}")
    
    @property
    def surface(self):
        """Calculate The Area of an Open Canal

        Returns:
            _type_:The Area in m^2
        """
        return np.nan
    
    @property
    def wet_perimeter(self):
        """Calculate The Wet Perimeter of an Open Channal

        Returns:
            _type_: The Wet Perimeter in m
        """
        return np.nan

    @property
    def hydraulic_radius(self):
        """Calculate The Rayon Hydraulic of an Open Channal

        Raises:
            ValueError:If Wetted perimeter is zero — invalid section

        Returns:
            _type_: The Rayon Hydraulic
        """

        P=self.wet_perimeter
        if P == 0:raise ValueError("Error: Wetted perimeter is zero — invalid section")
        hydraulic_radius=self.surface/self.wet_perimeter
        return hydraulic_radius

    @property
    def info(self) -> pd.DataFrame:
        """Give A DataFrame Sammury 

        Returns:
            _type_: DataFrame Sammury 
        """
        data=self.__dict__
        data=data|({"surface":self.surface,
                    "wet_perimeter":self.wet_perimeter,
                    "hydraulic_radius":self.hydraulic_radius})
        Table= pd.DataFrame(data=data,index=["Results"])             
        return Table.T

    def calculate_manning_discharge(self,slope_I: float,manning_n: float)-> float:
        """Calculate discharge using Manning's equation.
    
    Args:
        I (float): Bed slope (m/m)
        n (float): Manning roughness coefficient
    
    Returns:
        float: Discharge Q (m³/s)
        """
        for name,value in self.__dict__.items():
            if np.isnan(value):raise ValueError(f"Error: {name} is not fully defined")
        return manning(I=slope_I,
                       n=manning_n,
                       RH=self.hydraulic_radius,
                       A=self.surface
                    )

    
#============================================================================
#                              SUB - CLASSES
#============================================================================
      
    
@dataclass
class Rectangle(BaseShape):
    height:float = np.nan
    base:float = np.nan

    @property
    def surface(self):
        surface=self.base*self.height
        return surface
    
    @property
    def wet_perimeter(self):
        wet_perimeter=self.base + (2*self.height)
        return wet_perimeter
    

@dataclass
class Triangle(BaseShape):
    height:float = np.nan
    side_slope:float = np.nan
     
    @property 
    def surface(self):
        surface=self.side_slope*(self.height**2)
        return surface
    
    @property    
    def wet_perimeter(self):
        wet_perimeter=(2*self.height)*np.sqrt(1+(self.side_slope**2))
        return wet_perimeter
    
    
@dataclass
class Trapezoid(BaseShape):
    height:float = np.nan
    base:float = np.nan
    side_slope:float = np.nan
     
    @property
    def surface(self):        
        surface=(self.base*self.height)+(self.side_slope*(self.height**2))
        return surface
    
    @property  
    def wet_perimeter(self):
        wet_perimeter=self.base + (2 * self.height * np.sqrt(1 + self.side_slope**2))
        return wet_perimeter

@dataclass
class Circle(BaseShape):
    diameter: float = np.nan
    height: float = np.nan 
    

    def __post_init__(self):
        super().__post_init__()
        if self.height <= 0 or self.height > self.diameter:
            raise ValueError("Error: Height is greater then Diameter — Invalid Height")

    @property
    def _get_theta(self):
        # القيمة داخل الـ arccos يجب أن تكون بين -1 و 1
        return 2 * np.arccos(1- (2 * self.height / self.diameter))
    
    @property
    def surface(self):
        theta = self._get_theta
        surface = (self.diameter**2 / 8) * (theta - np.sin(theta))
        return surface
    
    @property
    def wet_perimeter(self):
        theta = self._get_theta
        wet_perimeter = (theta * self.diameter) / 2
        return wet_perimeter


    
    


