from datetime import date
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Student(db.Model):
    __tablename__ = "studenti"

    id_studenta = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(80), nullable=False)
    prezime = db.Column(db.String(80), nullable=False)
    broj_indeksa = db.Column(db.String(30), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    smer = db.Column(db.String(100), nullable=False)
    godina_studija = db.Column(db.Integer, nullable=False)

    prijave = db.relationship("Prijava", back_populates="student", cascade="all, delete-orphan")


class Konkurs(db.Model):
    __tablename__ = "konkursi"

    id_konkursa = db.Column(db.Integer, primary_key=True)
    naziv_konkursa = db.Column(db.String(150), nullable=False)
    datum_pocetka = db.Column(db.Date, nullable=False)
    datum_zavrsetka = db.Column(db.Date, nullable=False)
    skolska_godina = db.Column(db.String(20), nullable=False)

    programi = db.relationship("ProgramRazmene", back_populates="konkurs", cascade="all, delete-orphan")
    prijave = db.relationship("Prijava", back_populates="konkurs", cascade="all, delete-orphan")


class ProgramRazmene(db.Model):
    __tablename__ = "programi_razmene"

    id_programa = db.Column(db.Integer, primary_key=True)
    id_konkursa = db.Column(db.Integer, db.ForeignKey("konkursi.id_konkursa"), nullable=False)
    naziv_univerziteta = db.Column(db.String(150), nullable=False)
    drzava = db.Column(db.String(80), nullable=False)
    grad = db.Column(db.String(80), nullable=False)
    naziv_programa = db.Column(db.String(150), nullable=False)
    broj_slobodnih_mesta = db.Column(db.Integer, nullable=False, default=1)
    uslovi_za_prijavu = db.Column(db.Text, nullable=True)

    konkurs = db.relationship("Konkurs", back_populates="programi")
    prijave = db.relationship("Prijava", back_populates="program")


class Prijava(db.Model):
    __tablename__ = "prijave"

    id_prijave = db.Column(db.Integer, primary_key=True)
    id_studenta = db.Column(db.Integer, db.ForeignKey("studenti.id_studenta"), nullable=False)
    id_konkursa = db.Column(db.Integer, db.ForeignKey("konkursi.id_konkursa"), nullable=False)
    id_programa = db.Column(db.Integer, db.ForeignKey("programi_razmene.id_programa"), nullable=False)
    datum_prijave = db.Column(db.Date, nullable=False, default=date.today)
    broj_bodova = db.Column(db.Integer, nullable=False, default=0)
    status_prijave = db.Column(db.String(30), nullable=False, default="Podneta")
    status_dokumentacije = db.Column(db.String(30), nullable=False, default="Na proveri")
    napomena = db.Column(db.String(250), nullable=True)

    student = db.relationship("Student", back_populates="prijave")
    konkurs = db.relationship("Konkurs", back_populates="prijave")
    program = db.relationship("ProgramRazmene", back_populates="prijave")