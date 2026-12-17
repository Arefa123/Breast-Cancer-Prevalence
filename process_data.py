import json
import pandas as pd


def clean_continent_prevalence(
    csv_path: str = "breast-prevalence.csv",
    output_json: str = "breast_cancer_data.json",
):
  df = pd.read_csv(csv_path)

  # Standardize column names
  df.columns = df.columns.str.strip().str.lower().str.replace(".", "", regex=False).str.replace(" ", "_")

  # Clean numbers: remove spaces from 'prev_cases' and '%' from 'percent'
  df["prev_cases"] = (
      df["prev_cases"].astype(str).str.replace(" ", "", regex=False).str.strip().astype(int)
  )
  df["percent"] = (
      df["percent"].astype(str).str.replace("%", "", regex=False).str.strip().astype(float)
  )

  # Export to JSON
  records = df.to_dict(orient="records")
  total_cases = int(df["prev_cases"].sum())

  with open(output_json, "w", encoding="utf-8") as f:
    json.dump({"total_cases": total_cases, "data": records}, f, indent=2)

  print(f"Cleaned {len(records)} continents (Total cases: {total_cases:,}) -> {output_json}")


if __name__ == "__main__":
  clean_continent_prevalence()
