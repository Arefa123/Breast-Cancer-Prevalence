import json

import pandas as pd


def clean_and_export_breast_cancer_data(csv_path: str, output_json: str) -> None:
	"""Clean epidemiological CSV data and export records for a D3.js frontend."""
	df = pd.read_csv(csv_path)

	# Normalize headers to handle differences in spacing and capitalization.
	df.columns = (
		df.columns.astype(str)
		.str.strip()
		.str.lower()
		.str.replace(r"\s+", "_", regex=True)
	)

	required_cols = [
		"iso_code",
		"country",
		"region",
		"prevalence_rate",
		"incidence_rate",
		"mortality_rate",
		"year",
	]
	missing_cols = [column for column in required_cols if column not in df.columns]
	if missing_cols:
		raise ValueError(f"CSV is missing required columns: {', '.join(missing_cols)}")

	df = df[required_cols].dropna(
		subset=["iso_code", "prevalence_rate", "year"]
	).copy()
	if df.empty:
		raise ValueError("CSV contains no rows with a country code, prevalence, and year")

	rate_columns = ["prevalence_rate", "incidence_rate", "mortality_rate"]
	for column in rate_columns:
		df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0.0).round(2)

	df["year"] = pd.to_numeric(df["year"], errors="coerce")
	df = df.dropna(subset=["year"])
	if df.empty:
		raise ValueError("CSV contains no rows with a valid year")

	latest_year = int(df["year"].max())
	latest_data = df[df["year"] == latest_year].copy()
	latest_data["year"] = latest_year

	with open(output_json, "w", encoding="utf-8") as output_file:
		json.dump(
			{"year": latest_year, "data": latest_data.to_dict(orient="records")},
			output_file,
			indent=2,
			ensure_ascii=False,
		)

	print(
		f"Exported {len(latest_data)} cleaned country records "
		f"({latest_year}) to {output_json}"
	)


if __name__ == "__main__":
	# Replace the filename with your raw CSV file and uncomment to run.
	# clean_and_export_breast_cancer_data(
	#     "raw_globocan_breast_cancer.csv", "breast_cancer_data.json"
	# )
	print("Python data pipeline ready. Uncomment the sample call with your CSV file to run.")
