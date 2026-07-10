
projetos = []

class Project :
    
    def __init__(self, name, local, budget) :

        self.name = name 
        self.local = local
        self.budget = budget
    
    def print_data(self):
        print(f"Nome: {self.name}")
        print(f"Endereço: {self.local}")
        print(f"Orçamento: R$ {self.budget}")
        
def CreateProject() :

    nameProject = input('Nome do projeto: ')

    localProject = input('Localização: ')

    budgetProject = input('Orçamento: ')

    newProject = Project(name= nameProject, local=localProject, budget= budgetProject)

    projetos.append(newProject)

while True :
    
    print('''==============================
    GERENCIADOR DE OBRAS
==============================

[1] Criar nova obra
[2] Listar obras
[3] Editar obra
[4] Excluir obra
[5] Registrar despesa
[6] Registrar receita
[7] Visualizar informações da obra
[8] Gerar relatório

[0] Sair''')
    
    comand = int(input())

    match comand :

        case 0 : 

            break

        case 1 :

            CreateProject()

        case 2 :

            for index in range(len(projetos)) :

                projetos[index].print_data()