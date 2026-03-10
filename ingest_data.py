#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from tqdm.auto import tqdm
from sqlalchemy import create_engine


# Read a sample of the data
year = 2021
month = 1
prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
pg_user='root'
pg_password='root'
pg_host='localhost'
pg_port='5432'
pg_db='ny_taxi'
target_table = 'yellow_taxi_data'
chunksize=100000

dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

def run(year=year, month=month, prefix=prefix, pg_user=pg_user, pg_password=pg_password, pg_host=pg_host, pg_port=pg_port, pg_db=pg_db, target_table=target_table, chunksize=chunksize, dtype=dtype, parse_dates=parse_dates):

    df = pd.read_csv(
        prefix + f'yellow_tripdata_{year}-{month:02d}.csv.gz',
        nrows=100,
        dtype=dtype,
        parse_dates=parse_dates
    )

    engine = create_engine(f'postgresql+psycopg://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_db}')

    # print(pd.io.sql.get_schema(df, name='yellow_taxi_data', con=engine))


    df.head(n=0).to_sql(name=target_table, con=engine, if_exists='replace')


    df_iter = pd.read_csv(
        prefix + f'yellow_tripdata_{year}-{month:02d}.csv.gz',
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunksize
    )


    for df_chunk in df_iter:
        print(len(df_chunk))


    first = True


    for df_chunk in tqdm(df_iter):

        if first:
            # Create table schema (no data)
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists="replace")
            first=False
            print("Table created")

        # Insert chunk
        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists="append"
        )

        print("Inserted:", len(df_chunk))

if __name__ == "__main__":
    run()