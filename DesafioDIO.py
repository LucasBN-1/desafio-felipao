nomeheroi = "Homem Aranha"
nivelxp = (10001)

if nivelxp < 1000:
     nivel = "BRONZE"

elif nivelxp <= 2000:
     nivel = "FERRO"

elif nivelxp <= 5000:
     nivel = "PRATA"

elif nivelxp <= 7000:
     nivel =  "OURO"

elif nivelxp <= 8000:
     nivel = "PLATINA"

elif nivelxp <= 9000:
     nivel = "DIAMANTE"

elif nivelxp <= 10000:
     nivel = "IMORTAL"
else:
   nivel = "DEUS"

print( f"{nomeheroi} esta com xp nivel : {nivel}")
    
     
     

