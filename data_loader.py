import pandas as pd 
import time

def load_data(tabla, chunksize = 100000, max_retries = 3):
    #conexion a bdd (variable ya definida)
    conexion = "variable definida"

    offset = 0 
    df = pd.DataFrame()

    while True: 

        query = (f"""
                SELECT *
                FROM {tabla}
                LIMIT {chunksize}
                OFFSET {offset}
            """)
        
        for i in range (1, max_retries+1):
            try: 
                chunk = pd.read_sql(query, conexion)
                print(f"Leyendo chunk({offset} - {offset+chunksize}!)")
                break
            except Exception as e: 
                if i == max_retries:
                     raise RuntimeError(f"Falla de carga en {tabla}: {e}")
                time.sleep(5)
            

        if chunk.empty: 
            break

        # en este caso se esta guardando toda la tabla. lo que se podria hacer
        # en mage es hacer que en vez de acumular toda la tabla hacer el ELT por cada 
        # chunk, aplicando idempotencia. 
        df = pd.concat([df, chunk], ignore_index=True)
        print(f"Cargando chunk({offset} - {offset+chunksize}!)")
        offset += chunksize
        
    return df
