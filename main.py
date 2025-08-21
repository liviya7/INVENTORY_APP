
from lib.ProductManagementLib import ProductManagementLib
def main():
    
    # db1 = DBConnection()  # same obj
    # db2 = DBConnection()  # same obj
    # print(db1)
    # print(db2)#get connection from singleton
    # conn = DBConnection().get_connection()
    
    while True:
        print("\n=============PRODUCT MANAGEMENT MENU============")
        print("1.add product")
        print("2.display product")
        print("3.update product")
        print("4.search product")
        print("5.disable product")
        print("6.apply gst")
        print("7. exit")
        choice= input("enter your choice")
        if choice == "1":
            ProductManagementLib.add_product()    
        elif choice == "2":
            ProductManagementLib.display_all()
        elif choice == "3":
            ProductManagementLib.update_product()
        elif choice == "4":    
            ProductManagementLib.search_product()
        elif choice == "5":
            ProductManagementLib.disable_product()
        elif choice == "6":
            ProductManagementLib.apply_gst_to_product()
        elif choice == "7":
            break
        else:
            print("invalid choice")
                   
if __name__ == "__main__":
    main()