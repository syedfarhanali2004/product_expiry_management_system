from connection import get_connection
#\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def add_data():
      print("#----- adding Product Details -----")


      db=get_connection()
      cursor=db.cursor()
      while True:
          try:
              batch_no=input('enter batch number:')
              cursor.execute(''' select batch_no from medical_inventory where batch_no=(%s)''',(batch_no.lower(),))
              result=cursor.fetchone()

              if result is None:
                         break
              else:
                         raise Exception('this batch_no already exist')
          except Exception as e:
                         print(e)
                         
      product_name=input('enter product_name:')


      while True:
          try:
              qty=int(input('enter quantity:'))
              if isinstance(qty,int):
                           break
              else:
                     raise Exception('enter qty in number only')
          except Exception as e:
                     print(e)


      product_type=input('enter product type:')
      category=input('enter product category:')
      age_group=input('enter age_group:')
      manufacturing_date=input('enter maufacturing date:')
      expiry_date=input('enter expiry date:')



      cursor.execute('''insert into medical_inventory
                        (batch_no,product_name,qty,product_type,category,age_group,manufacturing_date,expiry_date)
                        values(%s,%s,%s,%s,%s,%s,%s,%s)''',(batch_no,product_name,qty,product_type,category,age_group,manufacturing_date,expiry_date))
      
      db.commit()
      print('added successful')
      cursor.close()
      db.close()

#\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def read_data():
      print("#----- reading Product Details -----")


      db=get_connection()
      cursor=db.cursor(dictionary=True)
      print('what do you want to see')
      print('1=everything')
      print('2=product_name')
      print('3=qty of product')
      print('4=product_type')
      print('5=product_category')
      print('6= checking every expired product_status')
      
      while True:
          try:
               choice=int(input('enter your choice between 1-6:'))
               if 1<=choice<=6:
                           break
               else:
                           raise Exception('enter choice between 1-6')
          except Exception as e:
                           print(e)  
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
      if choice==1:
                cursor.execute('select * from medical_inventory')
                result=cursor.fetchall()
                for i in result:
                              print(f'id:{i['sl_no']}|batch_no:{i['batch_no']}|product_name:{i['product_name']}|product_type:{i['product_type']}|category:{i['category']}|age_group:{i['age_group']}|manufacturing_date:{i['manufacturing_date']}|expiry_date:{i['expiry_date']}|product_status:{i['product_status']}')
 #-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


      elif choice==2:
          print('#----- reading product_name details -----#') 
          while True:
               try: 
                       
                   product_name=input('enter product_name:')
                
                   cursor.execute('''select * from medical_inventory where product_name=(%s)''',(product_name,))
                   result=cursor.fetchall()
                   if result:
                          break
                   else:
                       raise Exception('this product is not in database')
               except Exception as e:
                                print(e)
                                
          cursor.execute('''select * from medical_inventory where product_name=(%s)''',(product_name,))
          a=cursor.fetchall()
          if a is not None:
                           for i in a:
                                       print(f'id:{i['sl_no']}|batch_no:{i['batch_no']}|product_name:{i['product_name']}|category:{i['category']}|age_group:{i['age_group']}|manufacturing_date:{i['manufacturing_date']}|expiry_date:{i['expiry_date']}|product_status:{i['product_status']}')
                       
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


      elif choice==3:
          print('#---- reading qty of a product ----#')
          while True:
               try:    
                     
                   product_name=input('enter product_name:')
                
                   cursor.execute('''select * from medical_inventory where product_name=(%s)''',(product_name,))
                   result=cursor.fetchall()
                   if result:
                          break
                   else:
                       raise Exception('this product is not in database')
               except Exception as e:
                                print(e)
                                
          cursor.execute('''select * from medical_inventory where product_name=(%s)''',(product_name,))
          a=cursor.fetchall()
          if a:
                           for i in a:
                                        print(f'id:{i['sl_no']}|batch_no:{i['batch_no']}|product_name:{i['product_name']}|qty:{i['qty']}|age_group:{i['age_group']}|product_status:{i['product_status']}')

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
 
      elif choice==4:
          print('#----- reading product_type details -----#') 
          while True:
               try:      
                   product_type=input('enter product_type:')
                
                   cursor.execute('''select * from medical_inventory where product_type=(%s)''',(product_type,))
                   result=cursor.fetchall()
                   if result:
                           break
                   else:
                         raise Exception('this product is not in database')
               except Exception as e:
                                   print(e)

          cursor.execute('''select * from medical_inventory where product_type=(%s)''',(product_type,))
          a=cursor.fetchall()
          if a is not None:
                       for i in a:
                               print(f'id:{i['sl_no']} |batch_no:{i['batch_no']} |product_name:{i['product_name']} |product_type:{i['product_type']} |product_status:{i['product_status']}')
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

      elif choice==5:
          print('#----- reading product_category details -----#') 
          while True:
               try:      
                   product_category=input('enter product_category:')
                
                   cursor.execute('''select category from medical_inventory where category=(%s)''',(product_category,))
                   result=cursor.fetchall()
                   if result:
                            break
                   else:
                        raise Exception('this category of product is not available')
               except Exception as e:
                        print(e)
          cursor.execute('''select * from medical_inventory where category=(%s)''',(product_category,))
          a=cursor.fetchall()
          if a:
                       for i in a:
                               print(f'id:{i['sl_no']} |batch_no:{i['batch_no']} |product_name:{i['product_name']} |category:{i['category']} |product_status:{i['product_status']}')
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------

      elif choice==6:
                print('#----- reading product_status details -----#') 
                while True:
                          try:
                              product_status=input('enter product_status in E or NE:')
                              if product_status.upper()=='E' or product_status.upper()=='NE':
                                                                 break
                              else:
                                                                 raise Exception('enter E or NE only')
                          except Exception as e:
                                                                 print(e)

                if product_status.upper()=='E':
                     product='EXPIRED'
                     cursor.execute('''select sl_no,batch_no,product_name,product_status from medical_inventory where product_status=(%s)''',(product,))
                     result=cursor.fetchall()
                     if result:
                         for i in result:
                                  print(f'id:{i['sl_no']} |batch_no:{i['batch_no']} |product_name:{i['product_name']} |product_status:{i['product_status']}')
                     else:
                                  print('no product is expired right now')
                elif product_status.upper()=='NE':
                     product='EXPIRED'
                     cursor.execute('''select sl_no,batch_no,product_name,product_status from medical_inventory where product_status!=(%s)''',(product,))
                     result=cursor.fetchall()
                     if result:
                         for i in result:
                                  print(f'id:{i['sl_no']} |batch_no:{i['batch_no']} |product_name:{i['product_name']} |product_status:{i['product_status']}')
                     else:
                                  print('every product is expired')
      cursor.close()
      db.close()


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def update_data():

    print("#----- Updating Product Details -----")

    db = get_connection()
    cursor = db.cursor()

    print("1= product_name")
    print("2= qty")
    print("3= product_type")
    print("4= category")
    print("5= manufacturing_date")
    print("6= expiry_date")

    while True:
          try:
               choice=int(input('enter your choice between 1-6:'))
               if 1<=choice<=6:
                           break
               else:
                           raise Exception('enter choice between 1-6')
          except Exception as e:
                           print(e)  

    while True:
              try:
                   batch_no = input("Enter batch number: ")
                   cursor.execute('''select batch_no from medical_inventory where batch_no=(%s)''',(batch_no,))
                   res=cursor.fetchone()
                   if res:
                          break
                   else:
                              raise Exception('this batch_no not in database')
              except Exception as e:
                              print(e)
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    if choice == 1:
        print('#----- updating product_name -----#') 
        while True:
               try:      
                   old_product_name=input('enter old product_name:')
                
                   cursor.execute('''select * from medical_inventory where product_name=(%s)''',(old_product_name,))
                   result=cursor.fetchone()
                   if result:
                          break
                   else:
                       raise Exception('this product is not in database')
               except Exception as e:
                                print(e)

        new_product_name=input('enter old product_name:')
        cursor.execute(
            "UPDATE medical_inventory SET product_name=%s WHERE batch_no=%s",
            (new_product_name, batch_no)
        )
        print('updation successful')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    elif choice == 2:
        print('#----- updating qty of product -----#')
        while True:
               try:      
                   qty = int(input("Enter new quantity: "))
                
                   if isinstance(qty,int) :
                          break
                   else:
                       raise Exception('enter only in numbers')
               except Exception as e:
                                print(e)
        

        cursor.execute(
            "UPDATE medical_inventory SET qty=%s WHERE batch_no=%s",
            (qty, batch_no)
        )
        print('updation successful')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    elif choice == 3:
        print('#----- updating product_type -----#')
        while True:
               try:      
                   product_type=input('enter old product_type:')
                
                   cursor.execute('''select * from medical_inventory where product_type=(%s)''',(product_type,))
                   result=cursor.fetchone()
                   if result:
                          break
                   else:
                       raise Exception('this type of  product is not in database')
               except Exception as e:
                                print(e)


        type=input('enter new product_type:')
        cursor.execute(
            "UPDATE medical_inventory SET product_type=%s WHERE batch_no=%s",
            (type, batch_no)
        )
        print('updation successful')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    elif choice == 4:
        print('#----- updating product_category -----#')
        while True:
               try:
        
                   category=input('enter old product_category:')
                
                   cursor.execute('''select * from medical_inventory where category=(%s)''',(category,))
                   result=cursor.fetchone()
                   if result:
                          break
                   else:
                       raise Exception('this category of product is not in database')
               except Exception as e:
                                print(e)
        new_category=input('enter new_category:')
        cursor.execute(
            "UPDATE medical_inventory SET category=%s WHERE batch_no=%s",
            (new_category, batch_no)
        )
        print('updation successful')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    elif choice == 5:
        print('#----- updating product manufacturing date -----#')
        manufacturing_date=input('enter new manufacturing_date:')
        cursor.execute(
            "UPDATE medical_inventory SET manufacturing_date=%s WHERE batch_no=%s",
            (manufacturing_date, batch_no)
        )
        print('updation successful')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    elif choice == 6:
        print('#----- updating product expiry date -----#')

        expiry_date=input('enter new expiry_date:')

        cursor.execute(
            "UPDATE medical_inventory SET expiry_date=%s WHERE batch_no=%s",
            (expiry_date, batch_no)
        )
        print('updation successful')


    db.commit()

    cursor.close()
    db.close()
           
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def delete_data():
    print("#----- deleting Product Details -----")


    db = get_connection()
    cursor = db.cursor()

    while True:
               try:      
                   product_name=input('enter product_name:')
                
                   cursor.execute('''select * from medical_inventory where product_name=(%s)''',(product_name,))
                   result=cursor.fetchall()
                   if result is not None:
                                break
                   else:
                       raise Exception('this product is not in database')
               except Exception as e:
                                print(e)


    while True:
          try:
              batch_no=input('enter batch number:')
              cursor.execute(''' select batch_no from medical_inventory where batch_no=(%s)''',(batch_no.lower(),))
              result=cursor.fetchone()

              if result:
                         break
              else:
                         raise Exception('this batch_no not exist')
          except Exception as e:
                         print(e)

    
    cursor.execute('''DELETE FROM medical_inventory WHERE product_name  = (%s) AND batch_no=(%s)''',(product_name,batch_no))
    

    
    print("product deleted successfully")
    

    cursor.close()
    db.close()

if __name__ == "__main__":
    print("Main file executed directly")







                  