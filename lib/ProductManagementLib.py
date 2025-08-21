from dao.productDaoImple import ProductDaoImplemenation
from dao.AbstractProductDao import ProductDaoService
from models.product import Product
from datetime import datetime
class ProductManagementLib:
    
    'handels crud logic'
    
    dao_service:ProductDaoService=ProductDaoImplemenation()
    
    @staticmethod
    def display_all():
        products = ProductManagementLib.dao_service.display_all_products()
        for product in products:
            print(product)
            
    @staticmethod
    def add_product():
        product = Product()
        productname = input("enter the product name")
        product.set_product_name(productname)
        unitprice = float(input("enter the unit price"))
        product.set__unitprice(unitprice)
        categoryid = int(input("enter category id"))
        product.set_category_id(categoryid)
        
        m_date = input("enter manufacture date(dd/mm/yyyy)")
        util_date = datetime.strptime(m_date,"%d/%m/%Y")
        conv_m_date = util_date.date()
        #product =Product(productid, productname, unitprice, categoryid,conv_m_date)  validations const inakth kodukerrnn you can do it this way
        product.set_manufacture_date(conv_m_date)
        #product.set_is_active(is_active="y")
        
        
        if ProductManagementLib.dao_service.insert_products(product):
            print("inserted successfully")
        
        else:
            print("something went wrong")
            
    @staticmethod
    def update_product():
        searchid = int(input("enter the product id: "))
        #create a method in dao
        product = ProductManagementLib.dao_service.find_by_product_id(searchid)
        if not product:
            print("product not found")
            return
        print(product)
        confirm = input("do you want to edit this data? (y/n)")
        if confirm.lower() =='y':
            product.set_product_name(input("enter new product name"))
            product.set__unitprice(float(input("enter new unit price")))
            #pass the obj to dao update
            if ProductManagementLib.dao_service.update_product(product,searchid):
                print("updated successfully")
            else:
                print("something went wrong")
                
    @staticmethod            
    def search_product():
        searchid = int(input("enter the product id: "))
        #create a method in dao
        product = ProductManagementLib.dao_service.find_by_product_id(searchid)
        if not product:
            print("product not found")
            return
        print(product)
                
    @staticmethod
    def disable_product():
        searchid = int(input("enter the product id: "))
        #create a method in dao
        product = ProductManagementLib.dao_service.find_by_product_id(searchid)
        if not product:
            print("product not found")
            return
        print(product)
        
        if ProductManagementLib.dao_service.disable_product(product, searchid):
            print("disabled successfully")
        
        else:
            print("something went wrong")
        
        
    @staticmethod
    def apply_gst_to_product():
        product_id = int(input("enter the product id to apply gst"))  
        gst_percent = float(input("enter gst percent to apply "))
        if ProductManagementLib.dao_service.apply_gst(product_id,gst_percent):
            print(f"gst of {gst_percent} applied to product id {product_id}")
        else:
            print("fsiled to aplly gst")



