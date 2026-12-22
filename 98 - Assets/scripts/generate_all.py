"""
generate_all.py — Génère toutes les 12 figures scientifiques du coffre EPFL BA1.
Utilisation : python3 "98 - Assets/scripts/generate_all.py"
"""
import gen_math111
import gen_phys101
import gen_mse101


def main():
    gen_math111.run_all()
    gen_phys101.run_all()
    gen_mse101.run_all()
    print("Terminé : 12 figures générées dans 98 - Assets/")


if __name__ == "__main__":
    main()
