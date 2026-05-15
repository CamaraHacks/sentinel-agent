with open('meminfo', 'r') as file:
    line = []
    for lines in file:
        line.append(file.readline())


    resultado = {}
    for linha in line:
        key = linha.split(':')[0].strip()
        value = linha.split()[1].strip()
        resultado[key] =  int(value)
        
    return resultado
