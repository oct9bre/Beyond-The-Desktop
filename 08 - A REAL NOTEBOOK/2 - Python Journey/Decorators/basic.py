#%%
from functools import wraps
from pint import UnitRegistry,Quantity


def docrator(func):
    @wraps(func)
    def wraper(*args):
        print("before")
        func(*args)

        print("after")
    return wraper
        
@docrator
def say_hi(name):
    print(f'hi {name}')

say_hi("bro")


#%%

ureg=UnitRegistry()

def to_si_units():
    def decorator(func):
        @wraps(func)
        def wrapper(**kwargs):
            for k,v in kwargs.items():
                if isinstance(v,Quantity):
                    kwargs[k]=v.to_base_units()
            return func(**kwargs)
        return wrapper
    return decorator

@to_si_units()
def surface(
    h :float,
    b :float
) -> float:
    return h * b

surface(
    h= 300 * ureg.cmeter,
    b= 200 * ureg.cmeter
)

surface(b=2,h=3)


