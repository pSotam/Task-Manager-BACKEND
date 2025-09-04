from random import randint
from time import sleep
from datetime import datetime

loopGeral = 1

#listas
#listas de prioridade
highPri = []
mediumPri = []
lowPri = []

closeDl = []
farDl = []

#listas de exclusão
statusList = ['PENDING', 'ON PROGRESS', 'FINISHED']
prioList = ['HIGH', 'MEDIUM', 'LOW']

#listas de entrada
IDs = [-1]

#listas de mutáveis
tasks = {}

while loopGeral == 1:
    
    #MENU
    print(f'{'='*30}\n{'MENU'.center(30)}\n{'='*30}')
    menu = str(input('[ 1 ] Add new task\n'
    '[ 2 ] See Tasks\n' \
    '[ 3 ] Update Task\n' \
    '[ 4 ] Delete Task\n' \
    '[ 5 ] Get recommended tasks\nSelect your task: '))

    #GENERATE TASK
    if(menu == '1'):
        print('='*30)
        taskName = ''
        taskDesc = ''
        taskPrio = ''
        taskDeadline = ''
        taskStatus = ''
        ###########
        while taskName == '':
            taskName = str(input('Task name: '))
        while taskDesc == '':
            taskDesc = str(input('Task Description: '))
        while taskPrio == '' or taskPrio not in prioList:
            taskPrio = str(input('Task Priority [High/Medium/Low]: ')).upper().strip()
            if(taskPrio == '' or taskPrio not in prioList):
                 print('\033[31mInvalid Input! Try again...\033[m')
                 sleep(1)
                 continue
        while taskDeadline == '' or len(taskDeadline) != 10:
            taskDeadline = str(input('Set task deadline [dd/mm/yyyy]: ')).strip()
            if(taskDeadline == '' or len(taskDeadline) != 10):
                 print('\033[31mInvalid Input! Try again...\033[m')
                 sleep(1)
                 continue
        while taskStatus == '' or taskStatus not in statusList:
            taskStatus = str(input('Set task status [pending/on progress/finished]: ')).upper().strip()
            if(taskStatus == '' or taskStatus not in statusList):
                 print('\033[31mInvalid Input! Try again...\033[m')
                 sleep(1)
                 continue

        #CHECKS IF ID IS VALID
        idUnit = -1
        while idUnit in IDs:
            idUnit = randint(0,99999)
        IDs.append(idUnit)

        #CREATES NEW TASK
        task = {"TASK ID": idUnit,
            "Name": taskName,
            "Description": taskDesc,
            "Priority": taskPrio,
            "Deadline": taskDeadline,
            "Status": taskStatus}
        

        #ADDING TO PRIORITY LIST
        if(taskPrio == 'HIGH'):
                highPri.append(task)
        elif(taskPrio == 'MEDIUM'):
                mediumPri.append(task)
        elif(taskPrio == 'LOW'):
                lowPri.append(task)
        

        #FINISHING PROCESS
        tasks[idUnit] = task
        print('='*30)
        print('Task Sucessfully added!')
        
        sleep(2)

    #SEE TASKS    
    elif(menu == '2'):
        print('='*30)
        if not tasks:
            print("No tasks available!")
        else:
            print(f"HIGH PRIORITY TASKS: {highPri}")
            print(f"MEDIUM PRIORITY TASKS: {mediumPri}")
            print(f"LOW PRIORITY TASKS: {lowPri}")
            '''print(f'{'-'*15}\nHigh Priority Tasks: {highPri}\n{'-'*15}\nMedium Priority Tasks: {mediumPri}\n{'-'*15}\nLow Priority Tasks: {lowPri}')'''
        print('='*30)
        sleep(2)

    #UPDATE TASKS
    elif(menu == '3'):
        print('='*20)
        idKey = int(input('Enter the task ID: '))
        if(idKey in tasks):
            selectedTask = tasks[idKey]
            print('='*20)
            print('TASK FOUND!')
            print('='*20)
            '''print(f'Name : {selectedTask['Name']}')
            print(f'Description : {selectedTask['Description']}')
            print(f"Deadline: {selectedTask['Deadline']}")
            print(f"Priority: {selectedTask['Priority']}")
            print(f"Status: {selectedTask['Status']}")'''
            print(f"ID: {nextTask['TASK ID']}")
            print(f"Name: {nextTask['Name']}")
            print(f"Deadline: {nextTask['Deadline']}")
            print(f"Priority: {nextTask['Priority']}")
            print(f"Status: {nextTask['Status']}")
            while True: 
                print('Select item to update:\n' \
                '[ 1 ] Name\n' \
                '[ 2 ] Description\n' \
                '[ 3 ] Deadline\n' \
                '[ 4 ] Priority\n' \
                '[ 5 ] Status')
                editOption = str(input('Item: '))

                if(editOption == '1'):
                    print(f'nome atual: {f'{selectedTask['Name']}'}')
                    tasks[idKey] = ({'Nome': str(input('Insira o novo nome: '))})
                    exitUpdate = str(input('Update anything more?\n[Y/N]]: ')).strip().upper()
                    if(exitUpdate == 'Y'):
                        continue
                    else:
                         break
        else:
              print('='*20)
              print('Task not found!')
        sleep(2)

    #RECOMMENDED TASKS
    elif(menu == '5'):
        if not tasks:
            print("No tasks available!")
        else:
            today = datetime.today()

            # Searchs by deadline
            nextTask = min(
                tasks.values(),
                key=lambda t: abs(datetime.strptime(t["Deadline"], "%d/%m/%Y") - today)
            )

            print("\n📌 Next recommended task:")
            print(f"ID: {nextTask['TASK ID']}")
            print(f"Name: {nextTask['Name']}")
            print(f"Deadline: {nextTask['Deadline']}")
            print(f"Priority: {nextTask['Priority']}")
            print(f"Status: {nextTask['Status']}")
        sleep(2)
