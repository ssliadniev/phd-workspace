import argparse
import glob
import io
import os
import re

import pandas as pd


def process_tra_file(tra_filepath: str, keys_to_extract: list):
    """
    Extracts both requested metadata and the raw data table from a single .TRA file.
    """

    metadata = {key: None for key in keys_to_extract}
    data_lines = []
    is_data_section = False
    headers = []

    try:
        with open(tra_filepath, "r", encoding="utf-8", errors="replace") as file:
            for line in file:
                for key in keys_to_extract:
                    if line.startswith(key):
                        match = re.search(r"([0-9]+\.[0-9]+|[0-9]+)", line)

                        if match:
                            metadata[key] = float(match.group(1))

                if "Test time" in line and ";" in line:
                    is_data_section = True
                    headers = [h.strip() for h in line.split(";")]

                    continue

                if is_data_section:
                    if line.strip() == "" or line.strip() == "$":
                        continue

                    data_lines.append(line.strip())

        if data_lines and headers:
            data_str = "\n".join(data_lines)
            df = pd.read_csv(io.StringIO(data_str), sep=";", header=None, names=headers)

            return metadata, df
        else:
            return metadata, None

    except Exception as error:
        print(f"Error processing {tra_filepath}: {error}")
        return metadata, None


def main():
    parser = argparse.ArgumentParser(
        description="Extract metadata and combine raw data from .TRA files into a single dataset.")
    parser.add_argument("-i", "--input_dir", type=str, default=".",
                        help="Directory containing the .TRA files (default: current directory)")
    parser.add_argument("-o", "--output_file", type=str, default="Tensile_Dataset.csv",
                        help="Name of the output CSV file (default: Tensile_Dataset.csv)")
    parser.add_argument("-k", "--keys", nargs="+", default=["Specimen thickness", "Specimen width"],
                        help="A list of metadata variables to extract from the .TRA headers")

    args = parser.parse_args()

    input_dir = args.input_dir
    output_file = args.output_file
    keys_to_extract = args.keys

    if not os.path.isdir(input_dir):
        print(f"Error: Directory '{input_dir}' not found.")
        return

    all_tra_files = glob.glob(os.path.join(input_dir, "*.TRA"))

    valid_tra_files = []
    pattern = re.compile(r'^Tensile\d+\.TRA$', re.IGNORECASE)

    for file in all_tra_files:
        filename = os.path.basename(file)

        if pattern.match(filename):
            valid_tra_files.append(file)

    if not valid_tra_files:
        print(f"Error: No files matching the name 'Tensile{{number}}.TRA' were found in '{input_dir}'.")
        return

    valid_tra_files.sort(key=lambda f: int(re.search(r"\d+", os.path.basename(f)).group()))

    print(f"Found {len(valid_tra_files)} valid Tensile files. Starting extraction...\n")

    combined_data = []

    for tra_file in valid_tra_files:
        base_name = os.path.splitext(os.path.basename(tra_file))[0]

        metadata, df = process_tra_file(tra_file, keys_to_extract)

        if df is not None:
            df.insert(0, "Specimen_ID", base_name)

            for i, key in enumerate(keys_to_extract):
                col_name = key.replace(" ", "_")
                df.insert(i + 1, col_name, metadata[key])

            df.columns = [
                "Specimen_ID", "Specimen_thickness_mm", "Specimen_width_mm",
                "Test_time_s", "Standard_travel_mm", "Strain", "Standard_force_N"
            ]
            combined_data.append(df)

            meta_str = ", ".join([f"{k} = {v}" for k, v in metadata.items()])
            print(f"✅ Processed {base_name} | {meta_str}")
        else:
            print(f"❌ Failed to extract data table from {tra_file}")

    if combined_data:
        master_df = pd.concat(combined_data, ignore_index=True)
        master_df.to_csv(output_file, index=False)

        print(f"\n--- SUCCESS ---")
        print(f"Total files combined: {len(combined_data)}")
        print(f"Total data rows: {len(master_df)}")
        print(f"Saved perfectly formatted dataset as: {output_file}")
    else:
        print("\nNo data was processed.")


if __name__ == "__main__":
    main()
