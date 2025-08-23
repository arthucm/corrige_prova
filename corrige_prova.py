import pandas as pd
import numpy as np

basicos = 'eeeccececcccecbeeceeceebcbbcccbeebeecccebbcbebbeec'
especificos = 'ceeeeeecececccccceeebceeccbccebecbbbebbcbbbecceecebbcbcecebeeceebcecce'

print(f'Quantidade de questões conhecimentos básicos: {len(basicos)}')
print(f'Quantidade de questões conhecimentos específicos: {len(especificos)}')
print('')

b_certo = 0
b_errado = 0
b_em_branco = 0

for questao in basicos:
    if questao == 'c':
        b_certo += 1
    elif questao == 'e':
        b_errado += 1
    elif questao == 'b':
        b_em_branco += 1

print('Básicos:')
print(f'Quantidade certas: {b_certo}')
print(f'Quantidade erradas: {b_errado}')
print(f'Quantidade em branco: {b_em_branco}')
print('')

e_certo = 0
e_errado = 0
e_em_branco = 0

for questao in especificos:
    if questao == 'c':
        e_certo += 1
    elif questao == 'e':
        e_errado += 1
    elif questao == 'b':
        e_em_branco += 1

print('Específicos:')
print(f'Quantidade certas: {e_certo}')
print(f'Quantidade erradas: {e_errado}')
print(f'Quantidade em branco: {e_em_branco}')
print('')

gabarito_basico = 'E E E C C C C E C E E C C C E E C E E EE C E C C E E C C E E E E C E C C E E EE C E E E C C C C E'
gabarito_basico = gabarito_basico.replace(' ', '')
gabarito_basico = gabarito_basico.lower()

print(gabarito_basico)

gabarito_especifico = 'E E C C E C E E C E C C C C E E E C C CC C E C E C E C E E E E C C E C C E C EC C E E C E C C E E E E C C E C E E C EE C C E E C C E E C'
gabarito_especifico = gabarito_especifico.replace(' ', '')
gabarito_especifico = gabarito_especifico.lower()

print(gabarito_especifico)

print()
print('')

basicas_dict = {
    'm_bas':[l for l in basicos],
    'g_bas':[l for l in gabarito_basico]
}

basicas = pd.DataFrame(basicas_dict)
basicas['bas_ponto'] = np.where(basicas['m_bas'] == 'b', 0, 
                                np.where(basicas['m_bas'] == basicas['g_bas'], 1, -1))

nota_basicas = basicas['bas_ponto'].sum()

print(f'Nota básicas: {nota_basicas}')


especificas_dict = {
    'm_esp':[l for l in especificos],
    'g_esp':[l for l in gabarito_especifico]
}

especificas = pd.DataFrame(especificas_dict)
especificas['esp_ponto'] = np.where(especificas['m_esp'] == 'b', 0, 
                                np.where(especificas['m_esp'] == especificas['g_esp'], 1, -1))

nota_especificas = especificas['esp_ponto'].sum()
nota_total = nota_basicas + nota_especificas

print(f'Nota específicas: {nota_especificas}')
print(f'Nota total: {nota_total}')
