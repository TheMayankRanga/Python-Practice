class Store:
    count=0
    def __init__(self ,name , price):
        self.name=name
        self.price=price
        Store.count+=1
    @classmethod
    def Totalcount(cls):
        print(f"Total count is :{cls.count}")    
    
@staticmethod
def discount(price , discount):
    return price-(discount*price)/100

p1 = Store("Phone" , 35_000)
p2 = Store("Football" , 900)
p3 = Store("Football" , 900)
p4 = Store("Football" , 900)

#print(discount(35_000,10)) 
Store.Totalcount( )

    