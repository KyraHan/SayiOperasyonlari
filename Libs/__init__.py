def TryParse(value):
    try:
        value = float(value.replace(",", "."))
        return round(value), True
    except ValueError:
        exit("Geçersiz Sayı Girişi!")
        
def Debug(DevMode,*values):
    if DevMode:
        print("\033[33m[DEBUG]", *values ,"\033[0m");
