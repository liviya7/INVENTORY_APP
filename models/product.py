from datetime import date
import re
class Product:
    'python OOPS appplied'
    def __init__(self, productid=None, productName= None,unitprice=None, categoryid=None, manufacturedate=None,is_active="Y"):
        self.__productid = productid
        self.__productname = productName
        self.__unitprice = unitprice
        self.__category_id = categoryid
        self.__manufacture_date = manufacturedate
        self.__is_active = is_active
        
        #................
        #GETTERS AND SETTERS
        #................  can be done using annotators or normally like this
    def get_productid(self):
        return self.__productid
    def set_product_id(self, productid):
        self.__productid = productid
        
    def get_productname(self): #setter product name venm cz validate cheyaan alle edit cheynm angne ane setter venm here the value is not passed thru const
        return self.__productname
    def set_product_name(self, productname):
        'validate product name beffore setting (2-30 alphabets/underscore)'
        pattern = re.compile(r"^[A-Za-z_]{2,30}$") # r means raw text its a type of type casting string ine type cst cheyum as raw text
        while True:
            if pattern.match(productname):
                self.__productname = productname
                break
            else:
                print("\t\t invalid product name must have only alphabets & min character 3!!!")
                productname = input("\t\tenter product name again")
                
    def get_unitprice(self): #unitprice inu setter venm enn illa since const vazhi pass cheyan ivide validate nml cheyunila
        return self.__unitprice
    def set__unitprice(self, unitprice):
        self.__unitprice = unitprice
        
    def get_category_id(self):
        return self.__category_id
    def set_category_id(self,categoryid):
        self.__category_id = categoryid
        
    def get_manufacture_date(self):
        return self.__manufacture_date
    def set_manufacture_date(self, manufacturedate):
        if isinstance(manufacturedate,date):
            self.__manufacture_date= manufacturedate
            
        else:
            raise ValueError("manufacture date must be date object")
        
    def get_is_active(self):
        return self.__is_active
    def set_is_active(self, is_active):
        self.__is_active = is_active
        
    #override __str__
    def __str__(self):
        return f" productID :{self.__productid:<10}, ProductName: {self.__productname:<20}, categoryuid: {self.__category_id:<10}, unitprice:{self.__unitprice:<15}, Manufacture_date:{str(self.__manufacture_date):<15}, isactive:{self.__is_active:<10}"
        
            
    
    
        
    
        