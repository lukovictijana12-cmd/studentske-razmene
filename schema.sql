CREATE TABLE IF NOT EXISTS studenti (
    id_studenta INT AUTO_INCREMENT PRIMARY KEY,
    ime VARCHAR(80) NOT NULL,
    prezime VARCHAR(80) NOT NULL,
    broj_indeksa VARCHAR(30) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    smer VARCHAR(100) NOT NULL,
    godina_studija INT NOT NULL
);

CREATE TABLE IF NOT EXISTS konkursi (
    id_konkursa INT AUTO_INCREMENT PRIMARY KEY,
    naziv_konkursa VARCHAR(150) NOT NULL,
    datum_pocetka DATE NOT NULL,
    datum_zavrsetka DATE NOT NULL,
    skolska_godina VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS programi_razmene (
    id_programa INT AUTO_INCREMENT PRIMARY KEY,
    id_konkursa INT NOT NULL,
    naziv_univerziteta VARCHAR(150) NOT NULL,
    drzava VARCHAR(80) NOT NULL,
    grad VARCHAR(80) NOT NULL,
    naziv_programa VARCHAR(150) NOT NULL,
    broj_slobodnih_mesta INT NOT NULL DEFAULT 1,
    uslovi_za_prijavu TEXT NULL,
    CONSTRAINT fk_program_konkurs
        FOREIGN KEY (id_konkursa) REFERENCES konkursi(id_konkursa)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS prijave (
    id_prijave INT AUTO_INCREMENT PRIMARY KEY,
    id_studenta INT NOT NULL,
    id_konkursa INT NOT NULL,
    id_programa INT NOT NULL,
    datum_prijave DATE NOT NULL,
    broj_bodova INT NOT NULL DEFAULT 0,
    status_prijave VARCHAR(30) NOT NULL DEFAULT 'Podneta',
    status_dokumentacije VARCHAR(30) NOT NULL DEFAULT 'Na proveri',
    napomena VARCHAR(250) NULL,
    CONSTRAINT fk_prijava_student
        FOREIGN KEY (id_studenta) REFERENCES studenti(id_studenta)
        ON DELETE CASCADE,
    CONSTRAINT fk_prijava_konkurs
        FOREIGN KEY (id_konkursa) REFERENCES konkursi(id_konkursa)
        ON DELETE CASCADE,
    CONSTRAINT fk_prijava_program
        FOREIGN KEY (id_programa) REFERENCES programi_razmene(id_programa)
        ON DELETE RESTRICT
);