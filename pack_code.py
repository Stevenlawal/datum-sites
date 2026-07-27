import os

# Configuration: Define what folders and file extensions to ignore
IGNORE_FOLDERS = {
    '.venv', 'venv', 'env', '.vscode', '.git', 
    '__pycache__', 'node_modules', '.idea', 'build', 'dist'
}
IGNORE_EXTENSIONS = {
    '.pyc', '.pyo', '.exe', '.dll', '.so', '.png', 
    '.jpg', '.jpeg', '.gif', '.svg', '.ico', '.pdf', 
    '.zip', '.tar', '.gz', '.db', '.sqlite', '.log',
    '.glb', '.gltf', '.stl', '.obj', '.fbx'  # Blocks binary 3D assets
}

# Target file names to skip
IGNORE_FILES = {'pack_code.py', 'datum_codebase_context.txt', '.gitignore', 'package-lock.json'}

OUTPUT_FILENAME = 'datum_codebase_context.txt'

def pack_codebase():
    root_dir = os.getcwd()
    file_count = 0
    
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as outfile:
        outfile.write("==================================================\n")
        outfile.write("DATUM CODEBASE COMPLETE SYSTEM CONTEXT\n")
        outfile.write("==================================================\n\n")
        
        for dirpath, dirnames, filenames in os.walk(root_dir):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_FOLDERS]
            
            for filename in filenames:
                ext = os.path.splitext(filename)[1].lower()
                if filename in IGNORE_FILES or ext in IGNORE_EXTENSIONS:
                    continue
                    
                full_path = os.path.join(dirpath, filename)
                rel_path = os.path.relpath(full_path, root_dir)
                folder_name = os.path.dirname(rel_path) or "Root"
                
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as infile:
                        content = infile.read()
                        
                    outfile.write("==================================================\n")
                    outfile.write(f"DIRECTORY: {folder_name}\n")
                    outfile.write(f"FILE: {filename}\n")
                    outfile.write(f"RELATIVE PATH: {rel_path}\n")
                    outfile.write("==================================================\n")
                    outfile.write("```\n")
                    outfile.write(content)
                    outfile.write("\n```\n\n")
                    
                    file_count += 1
                    print(f"Packed: {rel_path}")
                except Exception as e:
                    print(f"Skipped {rel_path} due to error: {e}")
                    
        outfile.write("==================================================\n")
        outfile.write("END OF CODEBASE CONTEXT\n")
        outfile.write("==================================================\n")

    print(f"\nSuccess! Packed {file_count} source files into '{OUTPUT_FILENAME}'.")

if __name__ == '__main__':
    pack_codebase()