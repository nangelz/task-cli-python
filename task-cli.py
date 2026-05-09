import sys
import json
import os
import datetime



datos= []


# Funciones:

def add(valor):
    
    datacreate= datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dataUpdate= datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open('task.json', 'r') as file:
         python_obj = json.load(file)
         valor_dict ={
              "id": len(python_obj) + 1,
              "description": valor,
              "status": "todo",
               "createdAt": datacreate,
               "updatedAt": dataUpdate
         }        
         python_obj.append(valor_dict)

         print(f"Tipo de datos cargados: {type(python_obj)}")
         print(f"Contenido actual: {python_obj}")

    with open('task.json', 'w',encoding='utf-8') as f:
        json.dump(python_obj, f, indent=4, ensure_ascii=False)

def update(valor,valor2):
     dataUpdate= datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
     id_buscar = int(valor)
     with open('task.json', 'r') as file:
          python_obj= json.load(file)

          for tarea in python_obj:
               if tarea["id"] == id_buscar:
                    if str(valor2) == "done" or valor2 == "in-progress":
                         tarea["status"]= valor2
                         tarea["updatedAt"] = dataUpdate
                         print(f"ID: {tarea['id']} | {tarea['description']} [{tarea['status']}] | {tarea['updatedAt']}")
                    else:
                         tarea["description"]= valor2
                         tarea["updatedAt"] = dataUpdate
                         print(tarea['description'])
          
     with open('task.json', 'w',encoding='utf-8') as f:
          json.dump(python_obj, f, indent=4, ensure_ascii=False)

def delete(valor):
     
     id_buscar = int(valor)
     with open('task.json', 'r') as file:
          python_obj= json.load(file)

          python_obj = [t for t in python_obj if t["id"] != id_buscar]
     with open('task.json', 'w',encoding='utf-8') as f:
          json.dump(python_obj, f, indent=4, ensure_ascii=False) 


def list(valor):
 
     with open('task.json', 'r') as file:
          python_obj= json.load(file)
          for tarea in python_obj:
               if valor == None or tarea["status"] == valor:
                    print(f"ID: {tarea['id']} | {tarea['description']} [{tarea['status']}] | {tarea['updatedAt']}")
               


#codigo:



if os.path.exists("task.json"):
       
       opcion = sys.argv[1] if len(sys.argv) > 1 else None
       valor = sys.argv[2] if len(sys.argv) > 2 else None
       valor2= sys.argv[3] if len(sys.argv) > 3 else None 

       match opcion:
            case "add": 
                 add(valor)
            case "update": 
                 update(valor,valor2)
            case "delete": 
                 delete(valor)
            case "list": 
                 list(valor)
            case _: 
                 print(f"Error: tiene que usar de primero una de las opciones... add, update, delete o list.")  
                 

       
       print(f"primero fue: {opcion}, el segunodo es: {valor}, tercero:{valor2}")

else: 
    with open('task.json', 'w',encoding='utf-8') as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)




