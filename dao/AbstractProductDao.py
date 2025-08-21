from abc import ABC, abstractmethod
from typing import List
from models.product import Product
class ProductDaoService(ABC):
    @abstractmethod # in python we say decorator in java annotation say dec..add()
    def display_all_products(self)->List[Product]:
        '''fetch all products'''
        pass
    
    @abstractmethod # in python we say decorator in java annotation say dec..add()
    def insert_products(self)->bool: # -> this shows what type it returns just to make it understand
        '''insert a product to db'''
        pass
    
    @abstractmethod
    def find_by_product_id(self,product_id:int)->Product:
        '''find a product by id'''
        pass
    @abstractmethod
    def update_product(self, product,product_id:int)->bool:
        '''update a product by its ID'''
        pass
    
    @abstractmethod
    def disable_product(self, product, product_id:int)->bool:
        '''delete product by its id'''
        pass
    
    @abstractmethod
    def apply_gst(self,product_id:int, gst_percent:float)->bool:
        '''compute the gst of the product'''
        pass
    