# import os
# import pandas as pd

# def combine_csv_files_numeric(root_folder, output_file):
#     combined_data = []

#     # Walk through subfolders in numeric order
#     for root, dirs, files in os.walk(root_folder):
#         dirs.sort(key=lambda x: int(x))   # numeric sort for folders like 01,02,03...
#         files = sorted(files)             # alphabetical sort for files inside each folder
#         for file in files:
#             if file.endswith(".csv"):
#                 file_path = os.path.join(root, file)
#                 print(f"Reading: {file_path}")
#                 df = pd.read_csv(file_path)
#                 combined_data.append(df)

#     if combined_data:
#         final_df = pd.concat(combined_data, ignore_index=True)
#         final_df.to_csv(output_file, index=False)
#         print(f"\n✅ Combined CSV saved to: {output_file}")
#     else:
#         print("⚠️ No CSV files found.")

# # Example usage:
# combine_csv_files_numeric("/Users/het/Downloads/MuRAL", "combinedData.csv")

import os
import pandas as pd

def combine_csv_files_numeric(root_folder, output_file):
    combined_data = []
    
    # Walk through subfolders in numeric order
    for root, dirs, files in os.walk(root_folder):
        dirs.sort(key=lambda x: int(x))  # numeric sort for folders like 01,02,03...
        files = sorted(files)  # alphabetical sort for files inside each folder
        
        for file in files:
            if file.endswith(".csv"):
                file_path = os.path.join(root, file)
                print(f"Reading: {file_path}")
                
                df = pd.read_csv(file_path)
                
                # Extract folder name (session) from the path
                folder_name = os.path.basename(root)
                
                # Convert folder name to numeric while preserving leading zeros format
                try:
                    session_number = int(folder_name)  # This converts "01" to 1, "02" to 2, etc.
                except ValueError:
                    # If folder name is not numeric, use 0 for root or non-numeric folders
                    session_number = 0
                
                # Add session column as numeric
                df['session'] = session_number
                
                combined_data.append(df)
    
    if combined_data:
        final_df = pd.concat(combined_data, ignore_index=True)
        final_df.to_csv(output_file, index=False)
        print(f"\n✅ Combined CSV saved to: {output_file}")
        print(f"📊 Total rows: {len(final_df)}")
        print(f"📁 Sessions found: {sorted(final_df['session'].unique())}")
    else:
        print("⚠️ No CSV files found.")

# Example usage:
combine_csv_files_numeric("/Users/het/Downloads/MuRAL", "combinedData.csv")