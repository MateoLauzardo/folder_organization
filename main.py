from pathlib import Path 
from datetime import datetime
import re 


path = Path('D:\\VSCODE-project')

# True = only print what WOULD be renamed. Flip to False to actually rename.
DRY_RUN = False

# folders we never touch: renaming these breaks stuff
SKIP_FOLDERS = {
    '.venv',                    # renaming it breaks the interpreter path
    '8-8-26 CodeFileOrganizer', # this script lives here, don't rename it out from under itself
}

# test case
if not path.exists():
    print("The current directory does not exist.")
    exit()


# else do this
for every_file in path.iterdir():
    
    # the file name we r on in loop and its name 0(N)
    file_name = every_file.name

    # skip the folders on our do-not-touch list, plus hidden ones like .git / .vscode
    if every_file.is_dir() and (file_name in SKIP_FOLDERS or file_name.startswith('.')):
        continue
    
    # reads the file name and checks if it has a date format in it
    match = re.search(r'\d{4}-\d{2}-\d{2}', file_name)
    
    # if there is a match skip, cuz that file is chilling 
    if match: 
        continue 
    
    # else we grab the date file was made and rename 
    else:
        # get the date the file was made 
        file_date = datetime.fromtimestamp(every_file.stat().st_ctime).strftime('%Y-%m-%d')
        
        # rename file with the date in front of it
        new_file_name = f"{file_date}_{file_name}"
        new_file_path = every_file.parent / new_file_name

        
        if DRY_RUN:
            print(f"would rename: {file_name}  ->  {new_file_name}")
        else:
            every_file.rename(new_file_path)
            print(f"renamed: {file_name}  ->  {new_file_name}")
        
        

    
    
    