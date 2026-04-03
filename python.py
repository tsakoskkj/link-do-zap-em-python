import time

roxo = "\033[35m"

verde = "\033[32m"

reset = "\033[0m"

def line():
    lines= [
        verde+"O samba morreu"+reset,
        verde+"Trap tambem"+reset,
        roxo+"Tink wink"+reset,
        roxo+"Tink wink"+reset,
        verde+"E logo tambem o link"+reset

    ]
    

    for frase in lines:
        for letra in frase:
            print(letra,end='',flush=True)
            time.sleep(0.05)
        print()


line()

    