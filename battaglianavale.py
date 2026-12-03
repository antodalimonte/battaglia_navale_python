print("******Battaglia navale v 0.3******") 
#init delle variabili
DIM_GRIGLIA = 5
NAVI_TOTALI = 3
COLPI_DISPOSIZIONE = 10

SIMBOLO_ACQUA = "~"
SIMBOLO_NAVE = "N"
SIMBOLO_COLPITO = "X"
SIMBOLO_MANCATO = "O"

colpi_rimasti = COLPI_DISPOSIZIONE
colpite = 0
navi_colpite = 0
navi_posizionate = 0

plancia_mare = []
plancia_tiri = []

#  FUNZIONI  # 

#crea la griglia  
# la def puo prendere un valore da fuori(parametro) e poi eventualmente restituire un valore (return)
def crea_griglia(simbolo):
    griglia = []#utilizzabile solamente dentro la funzione crea_griglia  

    # righe e colonne hanno stessa dimensione
    for i in range(DIM_GRIGLIA):
        nuova_riga = []
        for c in range(DIM_GRIGLIA):
            nuova_riga.append(simbolo)#vado a creare lunga dim_griglia e la riempio con simbolo

        griglia.append(nuova_riga)
    return griglia  

def coordinata_valida(riga, colonna):
    if(riga > DIM_GRIGLIA or colonna > DIM_GRIGLIA or riga < 0 or colonna < 0):
        return False

def casella_occupata(riga, colonna):
    if plancia_mare[riga][colonna] == SIMBOLO_NAVE:
        return False

    
# Disponi le navi
def disponi_nave(riga, colonna):
    if not coordinata_valida(riga, colonna) or casella_occupata(riga, colonna):
        return False
    else:
        plancia_mare[riga][colonna] = SIMBOLO_NAVE
        return True

def stampa_griglia(griglia):
    for riga in griglia:
        print(" ".join(riga))#stampa la riga con uno spazio tra i simboli

plancia_mare = crea_griglia(SIMBOLO_ACQUA)
plancia_tiri = crea_griglia(SIMBOLO_ACQUA)

print(plancia_mare)
print(plancia_tiri)