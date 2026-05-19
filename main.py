from Ingestion.ingest import load_data
from Cleaning.clean import clean_data
from Transformation.transform import save_final
from Validation.valid import validate_data
import Config.config

#Extract
df = load_data(Config.config.RAW_DATA_PATH)

#Clean
df_clean = clean_data(df)

#STANDARDIZE COLUMNS
df_clean.columns = df_clean.columns.str.strip().str.replace(" ", "_")

#Save processed layer
df_clean.to_csv(Config.config.PROCESSED_DATA_PATH, index=False)

#Validate (before loading final)
validate_data(df_clean)

#Load into final DB
save_final(df_clean,Config.config.FINAL_DB_PATH)

print("ETL completed successfully ")