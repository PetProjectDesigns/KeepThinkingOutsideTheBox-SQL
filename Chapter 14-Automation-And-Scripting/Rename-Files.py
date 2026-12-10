import os

# --- CORE LOGIC: Rename the files ---
def rename_files(directory):
    count = 0
    for filename in os.listdir(directory):
        # Check if it's a .txt file AND hasn't been renamed yet
        if filename.endswith(".txt") and not filename.startswith("renamed_"):
            new_name = f"renamed_{filename}"
            
            # Combine directory path with filenames
            old_path = os.path.join(directory, filename)
            new_path = os.path.join(directory, new_name)
            
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")
            count += 1
    return count

if __name__ == "__main__":
    # Use "." to represent the current folder where the script is sitting
    current_directory = "." 
   
    # Run the rename function
    total = rename_files(current_directory)
    
    print(f"\nSuccess! {total} files have been renamed.")