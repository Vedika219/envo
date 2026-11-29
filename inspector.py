import pandas as pd
PLACEHOLDERS = ["na", "n/a", "nan", "none", "null", "nil", "missing", "-", "--"]
def load_raw_csv(file_path):
    df = pd.read_csv(file_path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    return df
 
def count_missing_markers(df):
        normalized_df = df.apply(lambda column: column.str.strip().str.lower())
        report ={ "empty":(normalized_df == "").sum()}
        for marker in PLACEHOLDERS:
            report[marker] = (normalized_df == marker).sum()
        return report

def inspect_column(series):
    normalized_series = series.str.strip().str.lower()

    total_values = len(series)

    condition = (normalized_series != "") & (~normalized_series.isin(PLACEHOLDERS))

    converted = pd.to_numeric(normalized_series, errors="coerce")

    numeric_count = converted.notna().sum()

    other_non_numeric = condition & converted.isna()

    other_non_numeric_values = series[other_non_numeric]

    other_non_numeric_counts = normalized_series[other_non_numeric].value_counts()

    other_non_numeric_original_counts = other_non_numeric_values.value_counts()

    empty_count = (normalized_series == "").sum()

    placeholder_count = normalized_series.isin(PLACEHOLDERS).sum()

    placeholder_counts = {}

    for i in PLACEHOLDERS:
        placeholder_counts[i] = int((normalized_series == i).sum())

    report = {
    "total_values": total_values,
    "numeric_count": int(numeric_count),
    "other_non_numeric_count": int(other_non_numeric.sum()),
    "other_non_numeric_counts": other_non_numeric_counts.to_dict(),
    "other_non_numeric_original_counts": other_non_numeric_original_counts.to_dict(),
    "empty_count":int(empty_count),
    "placeholder_count": int(placeholder_count),
    "placeholder_counts": placeholder_counts
}

    return report
    

if __name__ == "__main__":
    df = load_raw_csv('reference_old/tricky.csv')

    test_df = pd.DataFrame({
    "values": ["NA", " na ", " None ", "", "25"]
})

    print(count_missing_markers(test_df))
    
    print(df)
    print("Data types:")
    print(df.dtypes)
    print(df["temperature"].tolist()) 

    test_series = pd.Series([
       "Unknown",
       " UNKNOWN ",
       "unknown",
       "Sensor Error",
       "25",
       "NA",
       ""
   ])
   
    print(inspect_column(test_series))

    test_series = pd.Series(["NA", "None", "", "missing"])
    print(inspect_column(test_series))

    report = count_missing_markers(df)
    print(report)
    print(inspect_column(df["temperature"]))