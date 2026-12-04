
def chargercle(cle):
    import os    
    from dotenv import load_dotenv
    load_dotenv()
    cle_gemini = os.getenv('GEMINI-API-KEY')
    if cle_gemini==None:
     print('erreur')
    else:
     return cle_gemini
cle=chargercle("GEMINI-API-KEY")

print(cle)
