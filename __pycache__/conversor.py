# Sistema de conversão de temperatura ºC <-> ºF

# Método de conversão ºC para ºF
def cel_fah(cel):
    return (cel * 9 / 5) + 32  # Luma

# Método de conversão ºF para ºC
def fah_cel(fah):
    return (fah - 32) * 5 / 9  # Luma


# Testes
if __name__ == "__main__":
    print("Testando conversões:")
    print(f'0 ºC = {cel_fah(0)} ºF')
    print(f'-40 ºC = {cel_fah(-40)} ºF')
    print(f'38 ºC = {cel_fah(38)} ºF')

    print(f'32 ºF = {fah_cel(32)} ºC')
    print(f'-40 ºF = {fah_cel(-40)} ºC')
    print(f'100.4 ºF = {fah_cel(100.4)} ºC')

