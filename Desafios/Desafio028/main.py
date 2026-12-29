from Termostato import *


def main():
    tem = Termostato()
    try:
        tem.temperatura = 23.6
        tem.ftemperatura
    except Exception as e:
        print(f"Houve um problema: {e}")


if __name__ == "__main__":
    main()
