# Размеры сетки
rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))

for i in range(rows + 1):
    line = ""
    for j in range(cols + 1):
        if i % 2 == 0:
            # Горизонтальные линии из '-'
            line += "+--" if j < cols else "+"
        else:
            # Вертикальные линии из '|', только если внутри
            line += "|  " if j < cols else "|"
    print(line)