from email.mime import base
from functools import wraps


def class_function_dec(func):
    
    @wraps(func)
    def wrapper(self,*args, **kwargs):
        print(f"{func.__name__} executed successfully",)
    
    return wrapper

class ClassWrapperMeta(type):
    def __new__(base_class, name, subclass, attr):
        cls = super().__new__(base_class, name, subclass, attr)

        for attr_name in dir(cls):
            if attr_name.startswith("__"):
                continue

            attr_value = getattr(cls, attr_name)
        
            if callable(attr_value) and not isinstance(
                attr_value, (classmethod, staticmethod, property)
            ):
                setattr(cls, attr_name, class_function_dec(attr_value))
        
        return cls
    

class Base(metaclass=ClassWrapperMeta):
    def test(self):
        pass


if __name__=="__main__":
    b=Base()
    b.test()