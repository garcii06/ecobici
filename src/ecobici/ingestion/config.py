BASE_URL = "https://gbfs.mex.lyftbikes.com"
STATION_STATUS_PATH = "/gbfs/en/station_status.json"
STATION_INFORMATION_PATH = "/gbfs/en/station_information.json"
REQUEST_TIMEOUT_SECONDS = 10

SOURCE_NAME = "ecobici_gbfs"
PIPELINE_NAME = "ecobici_gbfs"
DATASET_NAME = "raw"
DEFAULT_DATABASE_PATH = "ecobici.duckdb"
DATABASE_PATH_ENV_VAR = "ECOBICI_DATABASE_PATH"
