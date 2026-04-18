import os
import math
import time
import sys

clear = lambda: os.system('cls')


'''
1) Modificar o exercicio condicional da equação do segundo grau  com a fórmula de baskara permitindo sua sua execução até o usuário desejar sair dele. Também estabeleça um número máximo de 3 tentativas de input para quaisquer dados de entrada solicitados errados e  
informe que o programa será finalizado ao usuáio pela inobservância dos requisitos de
entrada. Capture erros diversos que podem ocorrer durantes os procedimentos de entrada e processamento dos dados.
'''

# continuar_programa = "s"
# while continuar_programa.lower() == "s":
#     erro_fatal = False
#
#     tentativas = 0
#     a = None
#     while tentativas < 3:
#         try:
#             entrada = input("\nDigite o valor de a: ")
#             a = float(entrada)
#             if a == 0:
#                 print("Erro: 'a' não pode ser zero numa equação do 2º grau.")
#                 tentativas += 1
#             else:
#                 break
#         except Exception:
#             print("Erro: Entrada inválida. Digite um número.")
#             tentativas += 1
#
#         if tentativas == 3:
#             print("Programa finalizado pela inobservância dos requisitos de entrada.")
#             erro_fatal = True
#
#     if not erro_fatal:
#         tentativas = 0
#         b = None
#         while tentativas < 3:
#             try:
#                 b = float(input("Digite o valor de b: "))
#                 break
#             except Exception:
#                 print("Erro: Entrada inválida. Digite um número.")
#                 tentativas += 1
#             if tentativas == 3:
#                 print("Programa finalizado pela inobservância dos requisitos de entrada.")
#                 erro_fatal = True
#
#     if not erro_fatal:
#         tentativas = 0
#         c = None
#         while tentativas < 3:
#             try:
#                 c = float(input("Digite o valor de c: "))
#                 break
#             except Exception:
#                 print("Erro: Entrada inválida. Digite um número.")
#                 tentativas += 1
#             if tentativas == 3:
#                 print("Programa finalizado pela inobservância dos requisitos de entrada.")
#                 erro_fatal = True
#
#     if not erro_fatal:
#         try:
#             delta = (b ** 2) - (4 * a * c)
#
#             if delta < 0:
#                 print("Quantidade de raízes: Nenhuma (raiz negativa).")
#             elif delta == 0:
#                 x = (-b) / (2 * a)
#                 print("Quantidade de raízes: 1")
#                 print(f"Raiz: {x:.2f}")
#             else:
#                 raiz_delta = math.sqrt(delta)
#                 x1 = (-b + raiz_delta) / (2 * a)
#                 x2 = (-b - raiz_delta) / (2 * a)
#                 print("Quantidade de raízes: 2")
#                 print(f"Raiz 1: {x1:.2f}")
#                 print(f"Raiz 2: {x2:.2f}")
#         except Exception as e:
#             print(f"Ocorreu um erro inesperado no processamento: {e}")
#             erro_fatal = True
#
#     if erro_fatal:
#         break
#
#     continuar_programa = input("\nDeseja calcular outra equação? (s/n): ")
#
# print("Programa encerrado.")

'''
 2) Modificar o exercicio condicional de leitura de um código cifrado (protocolo) que contenha 10 caracteres de uma estação meteorológica permitindo sua sua execução até o usuário desejar sair dele. Também estabeleça um número máximo de 3 tentativas de input para quaisquer dados de entrada solicitados errados e  
informe que o programa será finalizado ao usuáio pela inobservância dos requisitos de
entrada. Capture erros diversos que podem ocorrer durantes os procedimentos de entrada e  processamento dos dados.
'''

# clear()
# print("Decifrador de Códigos Metereológicos")
# print("O Programa permite somente 3 (três) tentativas de execução, e será encerrado após as mesmas se esgotarem")
#
# tentativa = 0
#
# area = ""
#
# while True:
#     try:
#         codigo = input("Insira o Código de 10 Caracteres: ")
#
#         regiao = codigo[0:2]
#         temperatura = codigo[3:6]
#         pluviometria = codigo[6:]
#         temp = codigo[2]
#         sinal = ""
#
#         if tentativa == 3:
#             print("Você não tem mais tentativas restantes, o programa será finalizado!")
#             sys.exit('Saindo do Exercicio!')
#
#         else:
#             if len(codigo) < 10:
#                 tentativa = tentativa + 1
#                 print(f'O Codigo inserido tem menos que 10 (dez) caracteres, {3 - tentativa} tentativas restantes')
#
#             elif len(codigo) > 10:
#                 tentativa = tentativa + 1
#                 print(f'O Codigo inserido tem mais que 10 (dez) caracteres, {3 - tentativa} tentativas restantes')
#
#             elif len(codigo) == 10:
#                 if regiao == "01":
#                     area = "Sul"
#                 elif regiao == "02":
#                     area = "Norte"
#                 elif regiao == "03":
#                     area = "Leste"
#                 elif regiao == "04":
#                     area = "Oeste"
#                 else:
#                     print("Região inválida")
#                     tentativa = tentativa + 1
#
#                 if temp == "0":
#                     pass
#                 elif temp == "1":
#                     sinal = "-"
#                 else:
#                     print("Codigo invalido")
#                     tentativa = tentativa + 1
#
#                 temperatura = temperatura[:2] + "." + temperatura[2:]
#
#                 if pluviometria == "0000":
#                     pluviometria = "0"
#                 else:
#                     pluviometria = int(pluviometria)
#     except ValueError:
#         tentativa = tentativa + 1
#         print(f'Você inseriu um valor diferente de numeros inteiros, agora você tem {3 - tentativa} restante')
#         if tentativa == 3:
#             print("Você não tem mais tentativas restantes, o programa será finalizado!")
#             sys.exit('Saindo do Exercicio!')
#     except IndexError:
#         tentativa = tentativa + 1
#         print(f'Você inseriu um codigo invalido, agora você tem {3 - tentativa} restante')
#         if tentativa == 3:
#             print("Você não tem mais tentativas restantes, o programa será finalizado!")
#             sys.exit('Saindo do Exercicio!')
#     else:
#
#         print(f'Região: {area} | Temperatura: {sinal}{temperatura}°C | Pluviometria: {pluviometria}mm')
#
#         continuar = input("deseja refazer com outro código? (y/n) == ")
#         if continuar.upper() == "N":
#             break


'''
3) Faça o usuário entrar com dois valores valor mínimo e valor máximo
O seu algoritmo deverá decidir se a contagem que será feita é crescente ou decrescente que será mostrada ao usuário, se o 1 º numero digitado for maior que o 2 º então a contagem é decrescente e se acontecer o contrário, crescente
'''

# print('Insira dois numeros:')
#
# num1 = input('Primeiro numero: ')
# num2 = input('Segundo numero: ')
# data1 = 0
# data2 = 0
#
# try:
#     data1 = int(num1)
# except:
#     print(f'O dado "{num1}" não é aceito no sistema, tente novamente usando números inteiros')
#
# try:
#     data2 = int(num2)
# except:
#     print(f'O dado "{num2}" não é aceito no sistema, tente novamente usando números inteiros')
#
#
# if data1 > data2:
#     while data1 > data2:
#         print(data1, end=', ')
#         data1 = data1 - 1
#         if data1 == data2:
#             print(data2)
# else:
#     while data2 > data1:
#         print(data1, end=', ')
#         data1 = data1 + 1
#         if data1 == data2:
#             print(data2)

'''
 4) Faça um algoritmo que leia 4 números inteiros e através de uma
rotina de repetição e decisão se consiga mostrar na tela os números organizados de forma
crescente. Por enquanto não usar listas, conjuntos ou vetores, usar decisões e repetições somente pra resolver essa questão. Use o fluxograma que foi feito anteriormente para ajudar nessa questão.
'''

# running = True
# while running == True:
#     try:
#         print('Automatic 4 number sorting network in crescent order')
#         num1 = int(input('Insira o primeiro numero: '))
#         num2 = int(input('Insira o segundo numero: '))
#         num3 = int(input('Insira o terceiro numero: '))
#         num4 = int(input('Insira o quarto numero: '))
#         running = False
#     except:
#         print('Um dos dados inseridos não é um numero inteiro, por favor tente novamente')
#
#
# if running == False:
#     print(num1, num2, num3, num4)
#     if num1 > num3: #passo 1: numeros 1 e 3
#         num1, num3 = num3, num1
#         print(num1, num2, num3, num4)
#
#
#     if num2 > num4: #passo 2: numeros 2 e 4
#         num2, num4 = num4, num2
#         print(num1, num2, num3, num4)
#
#
#     if num1 > num2: #passo 3: numeros 1 e 2
#         num1, num2 = num2, num1
#         print(num1, num2, num3, num4)
#
#     if num3 > num4: #passo 4: numeros 3 e 4
#         num3, num4 = num4, num3
#         print(num1, num2, num3, num4)
#
#     if num2 > num3: #passo 5: numeros 2 e 3
#         num2, num3 = num3, num2
#         print(num1, num2, num3, num4)
#
#
#     if num1 < num2 < num3 < num4: #passo6: exibe o resultado da lista organizada
#         print(f'Os numeros inseridos organizados em ordem crescente ficam da seguinte maneira:\n',num1, num2, num3, num4)

'''
5) Repita o exercício, porém agora o usuário pode escolher se organizado de forma crescente ou decrescente
'''
#
# running = True
# chosen = True
# order = True
#
# while True:
#     while running == True:
#         try:
#             print('Automatic 4 number sorting network in crescent order')
#             num1 = int(input('Insira o primeiro numero: '))
#             num2 = int(input('Insira o segundo numero: '))
#             num3 = int(input('Insira o terceiro numero: '))
#             num4 = int(input('Insira o quarto numero: '))
#             running = False
#
#         except ValueError:
#             print('Um dos dados inseridos não é um numero inteiro, por favor tente novamente')
#
#
#     while order == True:
#         try:
#             choice = int(input("Escolha se quer na ordem Crescente[1] ou Decrescente[2]:\n"))
#             if choice == 1:
#                 chosen = True
#                 order = False
#             elif choice == 2:
#                 chosen = False
#                 order = False
#         except ValueError:
#             clear()
#             print("A escolha não foi reconhecida, por favor insira somente '1' ou '2' para escolher")
#
#
#     match chosen:
#         case True:
#             print("Os numeros serão organizador em ordem crescente")
#             if not running:
#                 if num1 > num3: #passo 1: numeros 1 e 3
#                     num1, num3 = num3, num1
#
#
#                 if num2 > num4: #passo 2: numeros 2 e 4
#                     num2, num4 = num4, num2
#
#
#                 if num1 > num2: #passo 3: numeros 1 e 2
#                     num1, num2 = num2, num1
#
#                 if num3 > num4: #passo 4: numeros 3 e 4
#                     num3, num4 = num4, num3
#
#                 if num2 > num3: #passo 5: numeros 2 e 3
#                     num2, num3 = num3, num2
#
#
#                 if num1 < num2 < num3 < num4: #passo6: exibe o resultado da lista organizada
#                     print(num1, num2, num3, num4)
#
#                     cont = input('Voce deseja reutilizar o codigo com outra combinacao numerica? (Y/N)').upper()
#                     if cont == 'N':
#                         pass
#                     elif cont == 'Y':
#                         running = True
#         case False:
#             print("Os numeros serao organizados em ordem decrescente")
#             if not running:
#                 if num1 > num3: #passo 1: numeros 1 e 3
#                     num1, num3 = num3, num1
#
#
#                 if num2 > num4: #passo 2: numeros 2 e 4
#                     num2, num4 = num4, num2
#
#
#                 if num1 > num2: #passo 3: numeros 1 e 2
#                     num1, num2 = num2, num1
#
#                 if num3 > num4: #passo 4: numeros 3 e 4
#                     num3, num4 = num4, num3
#
#                 if num2 > num3: #passo 5: numeros 2 e 3
#                     num2, num3 = num3, num2
#
#
#                 if num1 < num2 < num3 < num4: #passo6: exibe o resultado da lista organizada
#                     print(num4, num3, num2, num1)
#
#                 cont = input('Voce deseja reutilizar o codigo com outra combinacao numerica? (Y/N)').upper()
#                 if cont == 'N':
#                     break
#             elif cont == 'Y':
#                 running = True
#                 order = True






'''
6) Faça um contador de minutos e segundos com 02 casas decimais de formatação se assemelhando ao mostrador de um relógio XX:XX. O programa deve durar 1 minuto e os segundos do dia de seu aniversário. Pesquise uma forma de apagar o console através de comando no interpretador python para que funcione da seguinte forma:
00:00 ==> 1 segundo ==> apaga ==> 00:01 ==> 1 segundo ==> apaga ==> 00:02 ...
'''

# run = True
# while run:
#     seconds = 0
#     minutes = 0
#     try:
#         dia = int(input('Insira o dia do seu aniversário: '))
#     except ValueError:
#         print('O valor inserido não é compativel com o código, por favor, tente novamente somente com números inteiros')
#     else:
#         while True:
#             seconds = seconds + 1
#             time.sleep(1)
#             clear()
#             print(f'{minutes:02}:{seconds:02}')
#             if minutes == 1 and seconds == dia:
#                 break
#             if seconds == 59:
#                 seconds = -1
#                 minutes = minutes + 1
#         choice = input('Você quer executar com outra data(Y) ou voltar ao menu(N)? (Y/N) ').upper()
#         if choice == 'N':
#             break
