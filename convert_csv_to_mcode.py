"""
From csv file
timestamp,x,y,z,roll,pitch,yaw

To mcode file
~M x y z roll pitch yaw\r\n
"""
import csv, os, glob

PATH = "private"
CSV_PATH = os.path.join(PATH, "base_csv")
MCODE_PATH =  os.path.join(PATH, "base_mcode")

os.makedirs(CSV_PATH, exist_ok=True)
os.makedirs(MCODE_PATH, exist_ok=True)

for file_path in glob.glob(os.path.join(CSV_PATH, "*.csv")):
    data = []
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        data = [row for row in reader][1:]
        for i, row in enumerate(data):
            if not row: continue
            if row.__len__() != 7: continue
            try: data[i] = list(map(float, row))
            except: pass

    with open(file_path.replace(CSV_PATH, MCODE_PATH).replace(".csv", ".mcode"), "w") as f:
        for row in data:
            f.write(f"~M {row[1]:.2f} {row[2]:.2f} {row[3]:.2f} {row[4]:.2f} {row[5]:.2f} {row[6]:.2f}\r\n")