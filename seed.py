from datetime import date
from flask import Flask
from models import db, Student, Konkurs, ProgramRazmene, Prijava

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@127.0.0.1/razmena?charset=utf8mb4"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)


def init_db():
    with app.app_context():
        db.create_all()

        if Student.query.first() is not None:
            print("Baza već sadrži probne podatke.")
            return

        studenti_lista = [
            Student(ime="Ana", prezime="Petrović", broj_indeksa="2023/0145", email="ana.petrovic@example.com", smer="Poslovna informatika", godina_studija=3),
            Student(ime="Marko", prezime="Jovanović", broj_indeksa="2022/0312", email="marko.jovanovic@example.com", smer="Ekonomija", godina_studija=4),
            Student(ime="Jelena", prezime="Nikolić", broj_indeksa="2023/0089", email="jelena.nikolic@example.com", smer="Poslovna informatika", godina_studija=3),
            Student(ime="Luka", prezime="Đorđević", broj_indeksa="2022/0198", email="luka.djordjevic@example.com", smer="Informacioni sistemi", godina_studija=4),
            Student(ime="Milica", prezime="Stojanović", broj_indeksa="2023/0274", email="milica.stojanovic@example.com", smer="Međunarodni menadžment", godina_studija=3),
            Student(ime="Stefan", prezime="Kovačević", broj_indeksa="2021/0410", email="stefan.kovacevic@example.com", smer="Poslovna informatika", godina_studija=4),
            Student(ime="Teodora", prezime="Pavlović", broj_indeksa="2023/0356", email="teodora.pavlovic@example.com", smer="Finansije i računovodstvo", godina_studija=3),
            Student(ime="Nikola", prezime="Milić", broj_indeksa="2022/0064", email="nikola.milic@example.com", smer="Poslovna informatika", godina_studija=4),
            Student(ime="Katarina", prezime="Simić", broj_indeksa="2023/0192", email="katarina.simic@example.com", smer="Poslovna informatika", godina_studija=3),
            Student(ime="Filip", prezime="Tomić", broj_indeksa="2022/0285", email="filip.tomic@example.com", smer="Ekonomija", godina_studija=4),
            Student(ime="Sara", prezime="Vuković", broj_indeksa="2023/0411", email="sara.vukovic@example.com", smer="Informacioni sistemi", godina_studija=3),
            Student(ime="Vuk", prezime="Ristić", broj_indeksa="2022/0118", email="vuk.ristic@example.com", smer="Međunarodni menadžment", godina_studija=4),
        ]

        k1 = Konkurs(
            naziv_konkursa="Erasmus+ letnji semestar",
            datum_pocetka=date(2026, 10, 1),
            datum_zavrsetka=date(2026, 12, 20),
            skolska_godina="2026/2027",
        )
        k2 = Konkurs(
            naziv_konkursa="Bilateralne razmene - proleće",
            datum_pocetka=date(2026, 10, 15),
            datum_zavrsetka=date(2027, 1, 15),
            skolska_godina="2026/2027",
        )

        db.session.add_all(studenti_lista + [k1, k2])
        db.session.flush()

        p1 = ProgramRazmene(
            id_konkursa=k1.id_konkursa,
            naziv_univerziteta="Universidade do Porto",
            drzava="Portugal",
            grad="Porto",
            naziv_programa="Information Systems and Business",
            broj_slobodnih_mesta=1,
            uslovi_za_prijavu="Prosek najmanje 8.0 i engleski B2",
        )
        p2 = ProgramRazmene(
            id_konkursa=k1.id_konkursa,
            naziv_univerziteta="Università di Pisa",
            drzava="Italija",
            grad="Pisa",
            naziv_programa="Business Informatics",
            broj_slobodnih_mesta=1,
            uslovi_za_prijavu="Najmanje 90 ESPB bodova",
        )
        p3 = ProgramRazmene(
            id_konkursa=k1.id_konkursa,
            naziv_univerziteta="Universitat de València",
            drzava="Španija",
            grad="Valensija",
            naziv_programa="International Business & IT",
            broj_slobodnih_mesta=1,
            uslovi_za_prijavu="Prosek najmanje 8.2",
        )
        p4 = ProgramRazmene(
            id_konkursa=k1.id_konkursa,
            naziv_univerziteta="WU Wien (Vienna University of Economics and Business)",
            drzava="Austrija",
            grad="Beč",
            naziv_programa="Digital Economy and Management",
            broj_slobodnih_mesta=2,
            uslovi_za_prijavu="Engleski ili nemački B2",
        )
        p5 = ProgramRazmene(
            id_konkursa=k2.id_konkursa,
            naziv_univerziteta="Univerza v Ljubljani - Ekonomska fakulteta",
            drzava="Slovenija",
            grad="Ljubljana",
            naziv_programa="Business and Informatics",
            broj_slobodnih_mesta=1,
            uslovi_za_prijavu="Najmanje 60 ESPB bodova",
        )
        p6 = ProgramRazmene(
            id_konkursa=k2.id_konkursa,
            naziv_univerziteta="Technical University of Munich",
            drzava="Nemačka",
            grad="Minhen",
            naziv_programa="Management and Technology",
            broj_slobodnih_mesta=1,
            uslovi_za_prijavu="Prosek najmanje 8.5",
        )

        db.session.add_all([p1, p2, p3, p4, p5, p6])
        db.session.flush()

        s = {st.broj_indeksa: st for st in studenti_lista}

        prijave_lista = [
            Prijava(
                id_studenta=s["2023/0145"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p1.id_programa,
                datum_prijave=date(2026, 11, 5),
                broj_bodova=88,
                status_prijave="Odobrena",
                status_dokumentacije="Verifikovano",
                napomena="Sva dokumentacija uredno predata",
            ),
            Prijava(
                id_studenta=s["2022/0312"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p1.id_programa,
                datum_prijave=date(2026, 11, 7),
                broj_bodova=92,
                status_prijave="Nominovana",
                status_dokumentacije="Verifikovano",
                napomena="Nominovan u prvom krugu",
            ),
            Prijava(
                id_studenta=s["2023/0089"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p2.id_programa,
                datum_prijave=date(2026, 11, 10),
                broj_bodova=76,
                status_prijave="Podneta",
                status_dokumentacije="Na proveri",
                napomena="Čeka se potvrda o znanju jezika",
            ),
            Prijava(
                id_studenta=s["2022/0198"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p4.id_programa,
                datum_prijave=date(2026, 11, 12),
                broj_bodova=84,
                status_prijave="Odobrena",
                status_dokumentacije="Verifikovano",
                napomena="Spreman za nominaciju",
            ),
            Prijava(
                id_studenta=s["2023/0274"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p3.id_programa,
                datum_prijave=date(2026, 11, 14),
                broj_bodova=54,
                status_prijave="Odbijena",
                status_dokumentacije="Nije predato",
                napomena="Nedovoljan broj bodova za prag nominacije",
            ),
            Prijava(
                id_studenta=s["2022/0064"].id_studenta,
                id_konkursa=k2.id_konkursa,
                id_programa=p5.id_programa,
                datum_prijave=date(2026, 11, 16),
                broj_bodova=81,
                status_prijave="Podneta",
                status_dokumentacije="Verifikovano",
                napomena="Predato motivaciono pismo i plan studija",
            ),
            Prijava(
                id_studenta=s["2023/0192"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p2.id_programa,
                datum_prijave=date(2026, 11, 18),
                broj_bodova=86,
                status_prijave="Odobrena",
                status_dokumentacije="Verifikovano",
                napomena="Kompletna dokumentacija",
            ),
            Prijava(
                id_studenta=s["2022/0285"].id_studenta,
                id_konkursa=k2.id_konkursa,
                id_programa=p6.id_programa,
                datum_prijave=date(2026, 11, 19),
                broj_bodova=79,
                status_prijave="Podneta",
                status_dokumentacije="Na proveri",
                napomena="U toku provera proseka ocena",
            ),
            Prijava(
                id_studenta=s["2023/0411"].id_studenta,
                id_konkursa=k1.id_konkursa,
                id_programa=p4.id_programa,
                datum_prijave=date(2026, 11, 20),
                broj_bodova=90,
                status_prijave="Odobrena",
                status_dokumentacije="Verifikovano",
                napomena="Visok broj bodova na rang listi",
            ),
        ]

        db.session.add_all(prijave_lista)
        db.session.commit()
        print("Baza i prošireni probni podaci su uspešno kreirani.")


if __name__ == "__main__":
    init_db()