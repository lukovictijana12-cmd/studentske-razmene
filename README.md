# Upravljanje studentskim razmenama

Web aplikacija za upravljanje konkursima, partnerskim programima razmene i prijavama studenata.

## Pokretanje

1. Napravi i aktiviraj virtuelno okruženje:powershell
python -m venv venv
venv\Scripts\activate
2. Instaliraj pakete:powershell
pip install -r requirements.txt
3. Napravi bazu i ubaci probne podatke:
   powershell
python seed.py
4. Pokreni aplikaciju:powershell
python app.py
Otvori `[http://127.0.0.1:5000](http://127.0.0.1:5000)` u browseru.
