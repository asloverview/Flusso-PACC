import pandas as pd
from tkinter.filedialog import askopenfilename

def Caricamento_San():
        
        col_widths_san = [3,3,6,3,4,1,5,1,1,1,1,2,1,15,2,8,8,8,1,7,3,1,6,1,1,3,5,9,9,9,11,5,8,9,1,16,8,6,1,8,1,1,1,1,1,1,1,1,1,1,1,4,8,8,6,5,3] 
        columns_san=["Regione_Addebitante","Asl_Inviante","Struttura_Erogante","Branca_Specialistica","Branca_Tetti","Tipo_S","Distretto_S","Tipo_Prescrizione", "Modalita_Accesso", "Campo_Vuoto_1","Luogo_Erogazione", "Livello_Priorita","Campo_Vuoto_2","Numero_Ricetta", "Prog_Riga", "Data_Prescrizione","Data_Prenotazione","Data_Erogazione", "Campo_Vuoto_3","Codice_Prestazione", "Quantita", "Posizione_Ticket","Codice_Esenzione", "Esenzione_Reddito", "Onere_Prestazione","Numero_Mazzetta","Progressivo_Mazzetta", "Importo_Ticket", "Importo_Quota","Importo_Totale", "Crill", "Codice_Diagnosi","Campo_Vuoto_4","Codice_Catalogo_Regionale","Campo_Vuoto_5","Campo_ASL","Campo_Regione","Codice_S_Aggregata","Cronologia_Tempi_Massimi", "Campo_Regione_1","Regime_Erogativo","Err_01","Err_02","Err_03","Err_04","Err_05","Err_06","Err_07","Err_08","Err_09","Err_10","Identificativo_Anno","Identificativo_Struttura","Identificativo_Progressivo","Anno_Mese","Progressivo_Ricetta","CAmpo_Vuoto_6"]
        df_chunck = pd.read_fwf(
            askopenfilename(), 
            widths=col_widths_san, 
            names=columns_san,  
            decimal=',', 
            dtype={ 
                "Importo_Ticket":str, "Importo_Quota":str,"Importo_Totale":str,
                "Struttura_Erogante":str,"Branca_Specialistica":str,"Branca_Tetti":str, 
                "Prog_Riga":str, "Codice_Esenzione":str, "Onere_Prestazione":str,
                "Crill":str,"Codice_Catalogo_Regionale":str,"Cronologia_Tempi_Massimi":str, 
                "Anno_Mese":str, "Data_Erogazione":str  # NEW: assicuro testo
            }, 
            chunksize=50000 
        )
        df1 = pd.concat(df_chunck)

        # --- mese-anno (come avevi) ---
        df1["mese-anno"]=df1["Anno_Mese"].str[4:6]+"/"+df1["Anno_Mese"].str[0:4]  
        df1["mese-anno"]=pd.to_datetime(df1["mese-anno"], format="%m/%Y")

        # --- pulizia importi (come avevi) ---
        df1["Importo_Totale"]=df1["Importo_Totale"].str.replace(",",".")
        df1["Importo_Quota"]=df1["Importo_Quota"].str.replace(",",".")
        df1["Importo_Ticket"]=df1["Importo_Ticket"].str.replace(",",".")
        df1["Importo_Quota"]=df1["Importo_Quota"].astype(float).round(2)
        df1["Importo_Ticket"]=df1["Importo_Ticket"].astype(float).round(2)
        df1["Importo_Totale"]=df1["Importo_Totale"].astype(float).round(2)

        # --- identificativo (come avevi) ---
        df1 ["identificativo"]=df1["Identificativo_Anno"].astype(str)+df1["Identificativo_Struttura"].astype(str)+df1["Identificativo_Progressivo"].astype(str)

        # --- NEW: normalizzazione Data_Erogazione in ISO YYYY-MM-DD ---
        # formato di partenza tipico: '8012025,00' o '10122024,00'
        de = (
            df1["Data_Erogazione"]
            .astype(str)
            .str.replace(",00", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.replace(".", "", regex=False)
            .str.strip()
            .str.zfill(8)  # '8012025' -> '08012025'
        )
        mask_ok = de.str.fullmatch(r"\d{8}")
        df1.loc[mask_ok, "Data_Erogazione"] = pd.to_datetime(de[mask_ok], format="%d%m%Y").dt.strftime("%Y-%m-%d")
        df1.loc[~mask_ok, "Data_Erogazione"] = pd.NA  # valori non parsabili restano vuoti

        df= df1.drop([
            "Anno_Mese","Regione_Addebitante","Asl_Inviante","Tipo_S","Distretto_S","Codice_S_Aggregata", 
            "Tipo_Prescrizione", "Modalita_Accesso", "Campo_Vuoto_1","Luogo_Erogazione","Campo_Vuoto_2",
            "Numero_Ricetta","Data_Prescrizione","Data_Prenotazione","Campo_Vuoto_3","Codice_Prestazione",  
            "Posizione_Ticket", "Esenzione_Reddito", "Numero_Mazzetta","Progressivo_Mazzetta",  
            "Codice_Diagnosi","Campo_Vuoto_4","Campo_Vuoto_5","Campo_ASL","Campo_Regione", 
            "Campo_Regione_1","Regime_Erogativo","Err_01","Err_02","Err_03","Err_04","Err_05","Err_06",
            "Err_07","Err_08","Err_09","Err_10","Identificativo_Anno","Identificativo_Struttura",
            "Identificativo_Progressivo","Progressivo_Ricetta","CAmpo_Vuoto_6"
        ], axis=1)
        return df

def Caricamento_Ana ():
        
        col_widths_ana = [3,3,6,2,1,5,8,16,7,1,40,40,16,1,8,1,6,3,3,2,28,2,20,20,2,1,4,8,8]
        columns_ana=["Reg_Add","Asl_add","struttura", "CV", "Tipo_str","Distretto_str", "CV1", "Cod_Fis_Med", "Cod_Tim_Med", "Tipo_med","Cognome", "Nome", "Cod_Fis", "Sesso", "Data", "CV2", "Comune","Regione", "Asl", "Tipo_ric","Cod_ist_Com","Stato_estero", "Num.id.per", "Num.id.tess", "Prog_Riga", "Stampa","Identificativo_Anno", "Identificativo_Struttura","Identificativo_Progressivo", ]
        df_chunck= pd.read_fwf(askopenfilename(), widths=col_widths_ana, names=columns_ana,  decimal=',', dtype=str, chunksize=50000 )
        df1=pd.concat(df_chunck)
        df1 ["identificativo"]=df1["Identificativo_Anno"].astype(str)+df1["Identificativo_Struttura"].astype(str)+df1["Identificativo_Progressivo"].astype(str)+df1["Prog_Riga"].astype(str)
        df= df1.drop(["Reg_Add","Asl_add","struttura", "CV", "Tipo_str","Distretto_str", "CV1", "Cod_Fis_Med", "Cod_Tim_Med", "Tipo_med","Cognome", "Nome", "Sesso", "Data", "CV2", "Tipo_ric","Cod_ist_Com","Stato_estero", "Num.id.per", "Num.id.tess", "Prog_Riga", "Stampa","Identificativo_Anno", "Identificativo_Struttura","Identificativo_Progressivo",], axis=1)
        return df
        
a = Caricamento_San()

# impegnative: tolgo Data_Erogazione perché non serve
a_filter  = a[a["Prog_Riga"]=="99"]
data1 = a_filter.drop([
    "Codice_Catalogo_Regionale","Cronologia_Tempi_Massimi","Livello_Priorita","Prog_Riga",
    "Branca_Tetti","Branca_Specialistica", "Quantita", "Crill",
    "Data_Erogazione"  # NEW: esclusa dall'output impegnative
], axis=1)

# prestazioni: tengo Data_Erogazione (ora in ISO)
a_filter_1 = a[a["Prog_Riga"]!="99"]
data2 = a_filter_1.drop([
    "Prog_Riga","Importo_Ticket","Importo_Quota","Struttura_Erogante","mese-anno","Cronologia_Tempi_Massimi"
], axis=1)

data1.to_csv("C:/Users/utente/Desktop/file_pacc_bi/dati/_a.csv", sep=';', index=False,  float_format='%.2f', decimal=',')
data2.to_csv("C:/Users/utente/Desktop/file_pacc_bi/dati/_b.csv", sep=';', index=False,  float_format='%.2f', decimal=',')
