x = open(r'C:\Users\ASUS\Desktop\Hacker\Python Subject\Projek CSV.csv', 'r')
y = []
def cobaan():
    try:
        with x as file:
            baris_barisan = file.readlines()
            print("Isi file:")
            for baris in baris_barisan:
                print(baris, end='')  # Menghapus newline (\n)
                
    except FileNotFoundError:
        print("File tidak ditemukan. Pastikan nama dan lokasinya benar.")
    except PermissionError:
        print("Tidak memiliki izin untuk membaca file ini.")
    except Exception as e:
        print(f"Terjadi kesalahan tak terduga: {e}")


try:
    with x as f:
        print('isi file: ')
        lines = f.readlines()
        for line in lines:
            a = line.strip()
            if '[' or ']' or ',' in a:
                a.replace('[', '')
                a.replace(']', '')
                a.replace(',', '')
            print(a)
        print(y)
except:
    None