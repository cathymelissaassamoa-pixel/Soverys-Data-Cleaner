import pandas as pd

def clean_data(file_path):
    # Chargement des données
    df = pd.read_csv(file_path)
    
    # 1. Suppression des doublons (Crucial pour les fichiers clients !)
    initial_count = len(df) # la fonction len() sert à obtenir la longueur (le nombre d’éléments
    df.drop_duplicates(inplace=True)
    
    # 2. Nettoyage des espaces vides dans les noms/emails
    df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x) # df.apply applique la fonction sur chaque colonne, x représente une colonne, strip = supprimer les espaces, str sont stockées dans object 
    
    # 3. Formatage standard (ex: tout en minuscules pour les emails)
    if 'email' in df.columns:
        df['email'] = df['email'].str.lower()
        
    print(f"Nettoyage terminé. {initial_count - len(df)} doublons supprimés.")
    return df

# Exemple d'usage
# cleaned_df = clean_data('clients_bruts.csv')
