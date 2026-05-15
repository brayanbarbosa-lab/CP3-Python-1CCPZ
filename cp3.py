'''Sistema simples de monitoramento ambiental para identificar salas com possível
risco de calor excessivo.'''

temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]

Somatemperaturas = 0
sala = 0
Criticos = 0

MaiorCritico = 0
SalaMaiorRisco = 0

for temperatura in temperaturas:
    for info in temperatura:
        if info >= 33:
            Criticos += 1

        Somatemperaturas += info

    media = Somatemperaturas / len(temperatura)

    if Criticos > MaiorCritico:
        MaiorCritico = Criticos
        SalaMaiorRisco = sala + 1

    sala += 1

    print(f'Sala {sala}')
    print(f'Média: {media}')
    print(f'Registros Críticos: {Criticos}')
    print()

    Somatemperaturas = 0
    Criticos = 0

print(f'Sala com maior risco: Sala {SalaMaiorRisco}')