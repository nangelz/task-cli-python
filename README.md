TASK CLI

proyecto elaborado en python que trabaj recibiendo datos por consolas y 
crea una lista de las tareas realizadas y las guardas en un archivo . json

**funcionalidad:**

*para funcionar tienes que iniciar la aplicacion de la siguiente manera:*

- {python3 task-cli.py add "tarea nueva"} # para agregar nuevas tareas
  
- {python3 task-cli.py update "id" "nuevo valor"} # para actualizar tienes que colocar el numero del id de la tarea
   que quieres actualizar y despues la nueva tarea o si quieres colocar si esta esta en progreso o completada.
  ex: {python3 task-cli.py update 1 done}, {python3 task-cli.py update 1 in-progress}

- {python3 task-cli.py delete "id"} # para eleminir una tarea con referencia a su **id**

- {python3 tasl-cli.py list "filtro"} # para listar las tareas por medio de un filtro en especifico
 que puede ser = **todo, done, in-progress**

  *funciones que se pueden realizar:*
  - add
  - update
  - delete
  - list

  
https://roadmap.sh/projects/task-tracker
