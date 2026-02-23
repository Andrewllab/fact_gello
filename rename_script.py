# In order to upload the collected data to the NAS, the files need to be renamed to work with the fileystem.
# This script can be used to rename these files.

from pathlib import Path

def rename_files_in_folder(folder_path: str, search_char: str, replace_char: str):
    
    folder = Path(folder_path)

    for file_path in folder.rglob('*'):
        if file_path.is_file() and search_char in file_path.name:
            new_name = file_path.name.replace(search_char, replace_char)
            new_file_path = file_path.with_name(new_name)

            file_path.rename(new_file_path)
            print(f"Renamed: {file_path} -> {new_file_path}")


if __name__ == "__main__":
    #folder_path = "/media/irl-admin/93a784d0-a1be-419e-99bd-9b2cd9df02dc1/recordings_gello/rename"
    rename_files_in_folder(folder_path, ':', '_')
