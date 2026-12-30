
from pathlib import Path


def main():
    p= Path("C:/Users/José Gustavo/Downloads/personaje_sin_fondo.gif").stat().st_size
    print(p)
if __name__ == "__main__":
    main()
