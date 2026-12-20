# TODO: Rename the class, its attributes, and its methods so they say what they do
# TODO: Format the code the PEP 8 way: spaces, blank lines, one statement per line
# TODO: Add a class docstring and type hints to every method
# Keep the behavior: the last line must still print "Mouse: 23 left"
import numbers



class TechProduct:
    def __init__(self,name,quantity):
        self.name=name
        self.quantity=quantity

    def add(self,x): self.quantity+=x
    """Add x to self"""

    def reduce(self,x):
        """Takes x from self.q"""
        if x>self.quantity: raise ValueError("not enough")
        self.quantity-=x

    def stock(self): return self.name+": "+str(self.quantity)+" left"
ProductName=TechProduct("Mouse",23)
ProductName.add(3)
ProductName.reduce(5)
print(ProductName.stock())
