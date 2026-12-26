# Upravljanje studentskim razmenama

Web aplikacija za upravljanje konkursima, partnerskim programima razmene i prijavama studenata, uz zajedničku MySQL bazu i dodatni PHP prikaz.

- **Autor:** Tijana Lukovic (samostalan rad)
- **Predmet:** Razvoj softvera (2026/2027)
- **Repozitorijum:** `https://github.com/lukovictijana12-cmd/studentske-razmene` (grana `main`)

## Poslovni problem i izabrani obim

Aplikacija rešava problem evidencije partnerskih programa studentske razmene i prijava studenata na jednom mestu. Namenjena je za pregled dostupnih programa, podnošenje novih prijava, izmenu postojećih podataka i brisanje prijava kada je to poslovno opravdano.

U skladu sa izabranim obimom, implementiran je zaokružen osnovni tok:
- pregled prijava i partnerskih programa,
- dodavanje novog programa i nove prijave,
- izmena postojeće prijave,
- brisanje prijave,
- dodatni PHP prikaz podataka nad istom bazom (`db.php`, `index.php`).

Naprednije funkcionalnosti koje nisu neophodne za osnovni tok (npr. korisnička autentifikacija, slanje email obaveštenja i javni deployment) izostavljene su iz ovog obima. Baza je lokalna (`MySQL` — `razmena`, definisana u `schema.sql`) i zasnovana na ključnim entitetima iz ER modela (`studenti`, `konkursi`, `programi_razmene`, `prijave`).

## Tehnologije

- **Backend:** Python, Flask
- **Baza i ORM:** MySQL (`razmena`), PyMySQL, SQLAlchemy
- **Dodatni prikaz:** PHP (XAMPP / Apache)
- **Frontend:** HTML, Jinja2, CSS

## Rute i funkcionalnosti (CRUD)

- `/` (`index`) — pregled prijava (Read)
- `/programi` (`pregled_programa`) — pregled partnerskih programa (Read)
- `/programi/novi` (`novi_program`) — dodavanje novog programa (Create)
- `/prijave/nova` (`nova_prijava`) — podnošenje nove prijave (Create)
- `/prijave/<id>/izmeni` (`izmeni_prijavu`) — izmena postojeće prijave (Update)
- `/prijave/<id>/obrisi` (`obrisi_prijavu`, `POST`) — brisanje prijave (Delete)

## Pokretanje

1. Pokreni **Apache** i **MySQL** u XAMPP-u i proveri da postoji baza `razmena` (po potrebi uvezi `schema.sql` u phpMyAdmin-u).
2. Napravi i aktiviraj virtuelno okruženje:
   `python -m venv venv` i `venv\Scripts\activate`
3. Instaliraj pakete:
   `pip install -r requirements.txt`
4. Napravi tabele i ubaci probne podatke u MySQL bazu `razmena`:
   `python seed.py`
5. Pokreni Flask aplikaciju:
   `python app.py`, zatim otvori `http://127.0.0.1:5000` u browseru.
6. Za PHP prikaz (ako je folder kopiran/povezan u `htdocs`):
   otvori `http://localhost/studentske-razmene/index.php`.

## Provere i granični slučajevi

- **GS01 (Uspešan tok):** Unos validne prijave na `/prijave/nova` — prijava se čuva u MySQL bazi (`razmena`), prikazuje na `/` i u PHP prikazu, i ostaje sačuvana nakon restarta servera (`PASS`).
- **GS02 (Neispravan unos):** Slanje forme sa praznim obaveznim poljem ili neispravnim formatom — unos je odbijen uz poruku i bez novog zapisa u bazi (`PASS`).
- **GS03 (Poslovno pravilo):** Pokušaj prijave ili izmene koja krši ograničenje — radnja je odbijena, a stanje baze ostaje nepromenjeno (`PASS`).
- **GS04 (Brisanje / povezani podaci):** Brisanje prijave putem `POST /prijave/<id>/obrisi` — poštuje se pravilo nad povezanim podacima i prikazuje ažurirano stanje (`PASS`).

## Ograničenja

- Aplikacija koristi lokalnu MySQL bazu (`razmena`) namenjenu za demonstraciju i testiranje.
- Korisnički nalozi i prijava na sistem (autentifikacija) nisu uključeni u ovaj obim.

## AI statement

Pregled korišćenja AI pomoći po delovima projekta nalazi se u zasebnom dokumentu `AI_statement_Studentske_razmene.pdf`, kao i u fajlu `AI_statement.md` u repozitorijumu.