from pathlib import Path
import polars as pl

chicago_beach_water_quality_csv = Path(__file__).parent.parent.joinpath("data", "chicago_beach_water_quality.csv")

DATE_FORMAT_STR =  "%m/%d/%Y %I:%M:%S %p"

SCHEMA = {
    "Beach Name": pl.String,
    "Measurement Timestamp": pl.String,
    "Water Temperature": pl.String,
    "Turbidity": pl.String,
    "Transducer Depth": pl.String,
    "Wave Height": pl.String,
    "Wave Period": pl.String,
    "Battery Life": pl.String,
    "Measurement Timestamp Label": pl.String,
    "Measurement ID": pl.String,
}

df = pl.read_csv(chicago_beach_water_quality_csv, schema=SCHEMA)

# Transform datatypes
df = df.with_columns(
    measurement_timestamp=pl.col("Measurement Timestamp").str.to_datetime(format=DATE_FORMAT_STR),
    water_temperature=pl.col("Water Temperature").str.replace(",", "").cast(pl.Float32),
    turbidity=pl.col("Turbidity").str.replace(",", "").cast(pl.Float32),
    transducer_depth=pl.col("Transducer Depth").str.replace(",", "").cast(pl.Float32),
    wave_height=pl.col("Wave Height").str.replace(",", "").cast(pl.Float32),
    wave_period=pl.col("Wave Period").str.replace(",", "").cast(pl.Float32),
    battery_life=pl.col("Battery Life").str.replace(",", "").cast(pl.Float32),
    measurement_id=pl.col("Measurement ID"),
).select(
    "measurement_timestamp",
    "water_temperature",
    "turbidity",
    "transducer_depth",
    "wave_height",
    "wave_period",
    "battery_life",
    "measurement_id"
)

df.write_database("raw_beach_data", "postgresql://postgres:postgres@localhost:5432/jake", if_table_exists="replace")

print("Successfully imported data to postgres.")
