"""
Lista de exercícios pyhton introdução:

3 - Faça um programa que peça o tamanho de um arquivo para 
download (em MB) e a velocidade de um link de Internet (em Mbps), 
calcule e informe o tempo aproximado 
de download do arquivo usando este link (em minutos).

Detalhamento:

se a velocidade é em mega bits e o tamanho é em mega bytes, 
é necessário igualar as grandezas

Convertendo milhões de bytes (mega bytes)(MB) em milhões de bits (mega bits)(Mb)
se:
Byte para bits
1 byte = 8 bits

logo:
1 byte = 1 byte x 8 bits = 8 bits
1 byte = 1 x 8 = 8 bits


então de MB para Mb
1 milhões de bytes (MB) = 1 MB x 8 bits = 8 milhões de bits
1 MB = 1 x 8 = 8 Mb
Se um Byte equivale a 8 bits, então um Megabyte equivale a 8 Megabits.

logo
10 MB = 10 x 8 = 80 Mb

Após transformar MB em Mb, dividimos o tamanho do arquivo pela velocidade do link para descobrir o tempo.
Lembrando que a velocidade está Mbps, ou seja Mb por segundo, logo a resposta estará em segundos.
Convertemos os segundos em minutos dividindo o total em segundos pelo valor de uma hora em segundos.
Ex.: 120 segundos em hora = 120 seg (total) / 60 seg (uma hora) = 2 horas
120 / 60 = 2 horas
"""

def calculaDownload(tamanho, link):
    tempo = ((tamanho*8) /link) /60
    return tempo



def main():
    tamanho = float(input("Tamanho do arquivo em MB: "))
    link = float(input("Velocidade do link em Mbps: "))
    tempo = calculaDownload(tamanho,link)
    print(f"Tempo estimado de download: {tempo} min") 
if __name__ == "__main__":
    main()