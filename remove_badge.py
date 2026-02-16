import os

base_dir = r"c:\Users\hp\Desktop\Nexvity\PORTFOLIOS\real estate"
files_to_check = [
    r"REAL ESTATE_files\villar-template.webflow.4b32fa7f0.css",
    r"Properties_files\villar-template.webflow.4b32fa7f0.css",
    r"Blog_files\villar-template.webflow.4b32fa7f0.css",
    r"Contact_files\villar-template.webflow.4b32fa7f0.css"
]

search_str = ".w-webflow-badge{position:fixed !important;display:inline-block !important;"
replace_str = ".w-webflow-badge{position:fixed !important;display:none !important;"

for rel_path in files_to_check:
    file_path = os.path.join(base_dir, rel_path)
    if os.path.exists(file_path):
        print(f"Processing {file_path}...")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if search_str in content:
                new_content = content.replace(search_str, replace_str)
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print("  Replaced badge visibility.")
            else:
                s2 = ".w-webflow-badge {position:fixed !important;display:inline-block !important;" # space after badge
                if s2 in content:
                     new_content = content.replace(s2, replace_str)
                     with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                     print("  Replaced badge visibility (variant with space).")
                else:
                    print("  Target string not found.")
        except Exception as e:
            print(f"  Error: {e}")
    else:
        print(f"File not found: {file_path}")
