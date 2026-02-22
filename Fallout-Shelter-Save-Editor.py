import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import struct
import json
import re
import time

key_ints = [2815074099, 1725469378, 4039046167, 874293617, 3063605751, 3133984764, 4097598161, 3620741625]
iv_hex = "7475383967656A693334307438397532"

key = b''.join(struct.pack(">I", i) for i in key_ints)

iv = bytes.fromhex(iv_hex)
def decrypt_sav_file(file_path):
    try:
        with open(file_path, 'r') as file:
            base64_data = file.read()
        
        encrypted_data = base64.b64decode(base64_data)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        decrypted_data = cipher.decrypt(encrypted_data)
        
        try:
            plaintext = unpad(decrypted_data, AES.block_size)
        except ValueError:
            plaintext = decrypted_data
        
        ascii_text = plaintext.decode('utf-8')
        return ascii_text
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred during decryption: {e}")
        return None

def save_sav_file(file_path, content):
    try:
        byte_content = content.encode('utf-8')
        padded_content = pad(byte_content, AES.block_size)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        encrypted_data = cipher.encrypt(padded_content)
        base64_data = base64.b64encode(encrypted_data).decode('utf-8')
        
        with open(file_path, 'w') as file:
            file.write(base64_data)
        
        messagebox.showinfo("Success", "File saved successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred during encryption: {e}")

def update_vault_name(event):
    content = text_box.get('1.0', tk.END).strip()
    
    vault_name = entries[0].get()
    start_idx = content.find('"VaultName":')
    if start_idx != -1:
        start_idx += len('"VaultName":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        updated_content = content[:start_idx] + '"' + vault_name + '"' + content[end_idx:]
        text_box.delete('1.0', tk.END)
        text_box.insert(tk.END, updated_content)

def update_lunch_boxes(event):
    content = text_box.get('1.0', tk.END).strip()
    
    lunch_boxes_count = entries[3].get()
    if not lunch_boxes_count.isdigit():
        return
    
    lunch_boxes_count = int(lunch_boxes_count)
    start_idx = content.find('"LunchBoxesCount":')
    if start_idx != -1:
        start_idx += len('"LunchBoxesCount":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        updated_content = content[:start_idx] + str(lunch_boxes_count) + content[end_idx:]
        
        lunch_boxes_by_type_start = updated_content.find('"LunchBoxesByType":')
        if lunch_boxes_by_type_start != -1:
            lunch_boxes_by_type_start += len('"LunchBoxesByType":')
            lunch_boxes_by_type_end = updated_content.find(']', lunch_boxes_by_type_start) + 1
            new_lunch_boxes_by_type = ','.join(['3'] * lunch_boxes_count)
            updated_content = updated_content[:lunch_boxes_by_type_start] + '[' + new_lunch_boxes_by_type + ']' + updated_content[lunch_boxes_by_type_end:]
        
        text_box.delete('1.0', tk.END)
        text_box.insert(tk.END, updated_content)

def update_nuka_values(event):
    content = text_box.get('1.0', tk.END).strip()

    nuka_value = entries[1].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value):
        return 
    
    nuka_value = float(nuka_value)
    
    start_idx = content.find('"Nuka":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"Nuka":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    
    start_idx = content.find('"Nuka":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"Nuka":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1: 
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    
    start_idx = content.find('"Nuka":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"Nuka":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]

    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_nuka_Cola_Quantom_values(event):
    content = text_box.get('1.0', tk.END).strip()
    
    nuka_value = entries[2].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value):
        return
    
    nuka_value = float(nuka_value)
    
    start_idx = content.find('"NukaColaQuantum":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"NukaColaQuantum":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1: 
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"NukaColaQuantum":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"NukaColaQuantum":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"NukaColaQuantum":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"NukaColaQuantum":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_Food_values(event):

    content = text_box.get('1.0', tk.END).strip()
    

    nuka_value = entries[4].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value): 
        return
    

    nuka_value = float(nuka_value)
    

    start_idx = content.find('"Food":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"Food":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Food":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"Food":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1: 
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Food":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"Food":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_Water_values(event):

    content = text_box.get('1.0', tk.END).strip()
    

    nuka_value = entries[5].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value): 
        return 
    

    nuka_value = float(nuka_value)
    

    start_idx = content.find('"Water":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"Water":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1: 
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Water":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"Water":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1: 
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Water":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"Water":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_Energy_values(event):

    content = text_box.get('1.0', tk.END).strip()
    

    nuka_value = entries[6].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value):
        return
    

    nuka_value = float(nuka_value)
    

    start_idx = content.find('"Energy":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"Energy":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Energy":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"Energy":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"Energy":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"Energy":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_StimPack_values(event):

    content = text_box.get('1.0', tk.END).strip()
    

    nuka_value = entries[7].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value):
        return
    

    nuka_value = float(nuka_value)
    

    start_idx = content.find('"StimPack":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"StimPack":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"StimPack":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"StimPack":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"StimPack":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"StimPack":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)


def update_RadAway_values(event):

    content = text_box.get('1.0', tk.END).strip()
    

    nuka_value = entries[8].get()
    if not re.match(r'^\d*\.?\d*$', nuka_value):
        return
    

    nuka_value = float(nuka_value)
    

    start_idx = content.find('"RadAway":', content.find('"collectedRes":'))
    if start_idx != -1:
        start_idx += len('"RadAway":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"RadAway":', content.find('"previousVResources":'))
    if start_idx != -1:
        start_idx += len('"RadAway":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]
    

    start_idx = content.find('"RadAway":', content.find('"resources":'))
    if start_idx != -1:
        start_idx += len('"RadAway":')
        end_idx = content.find(',', start_idx)
        if end_idx == -1:  
            end_idx = content.find('}', start_idx)
        content = content[:start_idx] + f' {nuka_value}' + content[end_idx:]


    text_box.delete('1.0', tk.END)
    text_box.insert(tk.END, content)

def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("SAV Files", "*.sav")])
    if file_path:
        content = decrypt_sav_file(file_path)
        if content is not None:
            text_box.delete('1.0', tk.END)
            data = json.loads(content)
            vault_name = data.get("VaultName", "")
            Content_Json = json.dumps(data, indent=2)
            text_box.insert(tk.END, Content_Json)
            save_button.config(command=lambda: save_file(file_path))


            start_idx = Content_Json.find('"VaultName":')
            if start_idx != -1:
                start_idx += len('"VaultName":')
                end_idx = Content_Json.find(',', start_idx)
                if end_idx == -1:  
                    end_idx = Content_Json.find('}', start_idx)
                vault_name = Content_Json[start_idx:end_idx].strip().strip('"')
                entries[0].delete(0, tk.END)
                entries[0].insert(0, vault_name)


            start_idx = Content_Json.find('"LunchBoxesCount":')
            if start_idx != -1:
                start_idx += len('"LunchBoxesCount":')
                end_idx = Content_Json.find(',', start_idx)
                if end_idx == -1:  
                    end_idx = Content_Json.find('}', start_idx)
                lunch_boxes_count = Content_Json[start_idx:end_idx].strip()
                entries[3].delete(0, tk.END)
                entries[3].insert(0, lunch_boxes_count)

            stats_window = data.get("StatsWindow", {})
            vault_data = stats_window.get("vaultData", {})
            collected_res = vault_data.get("collectedRes", {})

            entries[1].delete(0, tk.END)
            entries[1].insert(0, str(collected_res.get("Nuka", "")))

            entries[2].delete(0, tk.END)
            entries[2].insert(0, str(collected_res.get("NukaColaQuantum", "")))

            entries[4].delete(0, tk.END)
            entries[4].insert(0, str(collected_res.get("Food", "")))

            entries[5].delete(0, tk.END)
            entries[5].insert(0, str(collected_res.get("Water", "")))

            entries[6].delete(0, tk.END)
            entries[6].insert(0, str(collected_res.get("Energy", "")))

            entries[7].delete(0, tk.END)
            entries[7].insert(0, str(collected_res.get("StimPack", "")))

            entries[8].delete(0, tk.END)
            entries[8].insert(0, str(collected_res.get("RadAway", "")))


            entries[0].bind("<KeyRelease>", update_vault_name)
            entries[1].bind("<KeyRelease>", update_nuka_values)
            entries[2].bind("<KeyRelease>", update_nuka_Cola_Quantom_values)
            entries[3].bind("<KeyRelease>", update_lunch_boxes)
            

def save_file(original_path):
    new_file_path = filedialog.asksaveasfilename(defaultextension=".sav", filetypes=[("SAV Files", "*.sav")])
    if new_file_path:
        content = text_box.get('1.0', tk.END).strip()
        save_sav_file(new_file_path, content)

def find_text():
    search_term = simpledialog.askstring("Find", "Enter the text to find:")
    if search_term:
        content = text_box.get('1.0', tk.END)
        text_box.tag_remove('highlight', '1.0', tk.END)
        start_index = '1.0'
        while True:
            start_index = text_box.search(search_term, start_index, stopindex=tk.END)
            if not start_index:
                break
            end_index = f"{start_index}+{len(search_term)}c"
            text_box.tag_add('highlight', start_index, end_index)
            start_index = end_index
        text_box.tag_configure('highlight', background='Orange')

def setup_keybindings():
    root.bind('<Control-f>', lambda event: find_text())

def start_drag(event):
    global x, y
    x = event.x_root
    y = event.y_root

def on_drag(event):
    global x, y
    dx = event.x_root - x
    dy = event.y_root - y
    x = event.x_root
    y = event.y_root
    root.geometry(f"+{root.winfo_x() + dx}+{root.winfo_y() + dy}")


def validate_input(char):
    return True


root = tk.Tk()
root.title("SAV File Editor")


root.overrideredirect(True)


root.config(bg="#636363")


root.geometry("800x400")
root.resizable(False, False)


header = tk.Frame(root, bg="#252525", height=20)
header.pack(fill=tk.X)


title_label = tk.Label(header, text="Fallout Shelter - Save Editor", bg="#252525", fg="white", font=("Arial", 12))
title_label.pack(side=tk.TOP, pady=2)


header.bind("<Button-1>", start_drag)
header.bind("<B1-Motion>", on_drag)


frame = tk.Frame(root, bg="#636363")
frame.pack(padx=5, pady=5, expand=True, fill=tk.BOTH)


text_frame = tk.Frame(frame, bg="#636363")
text_frame.grid(row=0, column=0, sticky='nsew')

text_box = tk.Text(text_frame, height=19.5, width=80, bg="#252525", fg="white", insertbackground="white")
text_box.grid(row=0, column=0, sticky='nsew')

scroll_bar = tk.Scrollbar(text_frame, command=text_box.yview)
scroll_bar.grid(row=0, column=1, sticky='ns')

text_box.config(yscrollcommand=scroll_bar.set)


button2_frame = tk.Frame(frame, bg="#636363")
button2_frame.place(x=0, y=333) 


button_color = "#252525"
text_color = "white"

open_button = tk.Button(button2_frame, text="Open", command=open_file, width=15, bg=button_color, fg=text_color)
open_button.grid(row=0, column=0, padx=5)

save_button = tk.Button(button2_frame, text="Save", command=lambda: save_file(None), width=15, bg=button_color, fg=text_color)
save_button.grid(row=0, column=1, padx=5)


button_frame = tk.Frame(frame, bg="#636363")
button_frame.grid(row=0, column=1, padx=10, pady=0, sticky='ns')

entry_labels = [
    "Vault Name:", "Caps:", "Nuka-Cola:", "Lunch Boxes:", "Food:", 
    "Water:", "Energy:", "StimPacks:", "RadAway:"
]

entries = []
for label_text in entry_labels:
    label = tk.Label(button_frame, text=label_text, bg="#636363", fg="white")
    label.pack(anchor=tk.W)
    
    validate_cmd = root.register(validate_input)
    entry = tk.Entry(button_frame, bg="#252525", fg="white", insertbackground="white", validate="key", validatecommand=(validate_cmd, "%S"))
    entry.pack(fill=tk.X, pady=0)
    entries.append(entry)

setup_keybindings()

root.mainloop()
