class Accidente:
    __tabla:list
    
    def __init__ (self):
        self.__tabla=[]
        
    def Cerear (self, filas=19, columnas=12):
        for i in range(filas):
           for j in range(columnas):
               self.__tabla[i][j]=0
               
    def CargarTabla (self, dpto, mes, cant):
        self.__tabla[dpto-1][mes-1]+=cant
        
    def getAccidentes (self, dpto, mes):
        return self.__tabla[dpto-1][mes-1]
        
    def BuscarIndiceMayor (self, mes):
        max=0
        for dpto in 19:
            if self.getAccidentes(dpto, mes-1) > max:
                max =self.getAccidentes(dpto, mes-1)
                indice=dpto
        return indice
    
    def CantTotalAccidentes (self, nom, GestorDpto):
        i=GestorDpto.BuscarIndice(nom)
        acum=0
        for j in range(12):
            acum+=self.__tabla[i][j]
        return acum
    
    
            
        