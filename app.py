from datetime import date
from flask import Flask, flash, redirect, render_template, request, url_for
from models import Konkurs, Prijava, ProgramRazmene, Student, db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@127.0.0.1/razmena?charset=utf8mb4"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "razvoj-softvera-2026-tajni-kljuc"

db.init_app(app)

DOZVOLJENI_STATUSI = ["Podneta", "Odobrena", "Odbijena", "Nominovana"]
STATUSI_DOKUMENTACIJE = ["Nije predato", "Na proveri", "Verifikovano"]


def obezbedi_bazu():
    with app.app_context():
        db.create_all()


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    status_filter = request.args.get("status", "").strip()
    konkurs_id = request.args.get("konkurs_id", "").strip()

    upit = Prijava.query.join(Student).join(ProgramRazmene).join(Konkurs)

    if q:
        sadrzaj = f"%{q}%"
        upit = upit.filter(
            db.or_(
                Student.ime.ilike(sadrzaj),
                Student.prezime.ilike(sadrzaj),
                Student.broj_indeksa.ilike(sadrzaj),
                ProgramRazmene.naziv_univerziteta.ilike(sadrzaj),
                ProgramRazmene.grad.ilike(sadrzaj),
                ProgramRazmene.drzava.ilike(sadrzaj),
                ProgramRazmene.naziv_programa.ilike(sadrzaj),
            )
        )

    if status_filter and status_filter in DOZVOLJENI_STATUSI:
        upit = upit.filter(Prijava.status_prijave == status_filter)

    if konkurs_id.isdigit():
        upit = upit.filter(Prijava.id_konkursa == int(konkurs_id))

    prijave = upit.order_by(Prijava.broj_bodova.desc(), Prijava.id_prijave.desc()).all()
    konkursi = Konkurs.query.order_by(Konkurs.naziv_konkursa).all()
    programi = ProgramRazmene.query.order_by(ProgramRazmene.naziv_univerziteta).all()
    studenti = Student.query.order_by(Student.prezime, Student.ime).all()

    ukupno_prijava = Prijava.query.count()
    broj_nominovanih = Prijava.query.filter_by(status_prijave="Nominovana").count()
    ukupno_mesta = sum(pr.broj_slobodnih_mesta for pr in programi)

    return render_template(
        "index.html",
        prijave=prijave,
        konkursi=konkursi,
        programi=programi,
        studenti=studenti,
        statusi=DOZVOLJENI_STATUSI,
        q=q,
        status_filter=status_filter,
        konkurs_id=konkurs_id,
        ukupno_prijava=ukupno_prijava,
        broj_nominovanih=broj_nominovanih,
        ukupno_mesta=ukupno_mesta,
    )


@app.route("/programi")
def pregled_programa():
    programi = ProgramRazmene.query.order_by(ProgramRazmene.naziv_univerziteta).all()
    ukupno_mesta = sum(pr.broj_slobodnih_mesta for pr in programi)
    return render_template("programi.html", programi=programi, ukupno_mesta=ukupno_mesta)


@app.route("/prijave/nova", methods=["GET", "POST"])
def nova_prijava():
    studenti = Student.query.order_by(Student.prezime, Student.ime).all()
    konkursi = Konkurs.query.order_by(Konkurs.naziv_konkursa).all()
    programi = ProgramRazmene.query.order_by(ProgramRazmene.naziv_univerziteta).all()

    if request.method == "POST":
        id_studenta_raw = request.form.get("id_studenta", "").strip()
        id_konkursa_raw = request.form.get("id_konkursa", "").strip()
        id_programa_raw = request.form.get("id_programa", "").strip()
        bodovi_raw = request.form.get("broj_bodova", "").strip()
        status_dok = request.form.get("status_dokumentacije", "Na proveri").strip()
        napomena = request.form.get("napomena", "").strip()

        if status_dok not in STATUSI_DOKUMENTACIJE:
            status_dok = "Na proveri"

        if not (id_studenta_raw.isdigit() and id_konkursa_raw.isdigit() and id_programa_raw.isdigit()):
            flash("Morate izabrati studenta, konkurs i program razmene.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=None,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        try:
            broj_bodova = int(bodovi_raw)
        except ValueError:
            flash("Broj bodova mora biti ceo broj.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=None,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        if broj_bodova < 0 or broj_bodova > 100:
            flash("Broj bodova mora biti između 0 i 100.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=None,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        student = Student.query.get(int(id_studenta_raw))
        konkurs = Konkurs.query.get(int(id_konkursa_raw))
        program = ProgramRazmene.query.get(int(id_programa_raw))

        if not student or not konkurs or not program:
            flash("Izabrani povezani podatak ne postoji u bazi.", "error")
            return redirect(url_for("nova_prijava"))

        if program.id_konkursa != konkurs.id_konkursa:
            flash("Izabrani program razmene ne pripada izabranom konkursu.", "error")
            return redirect(url_for("nova_prijava"))

        postojeca = Prijava.query.filter_by(
            id_studenta=student.id_studenta,
            id_konkursa=konkurs.id_konkursa,
            id_programa=program.id_programa,
        ).first()
        if postojeca:
            flash("Student već ima prijavu za ovaj program u okviru izabranog konkursa.", "error")
            return redirect(url_for("nova_prijava"))

        nova = Prijava(
            id_studenta=student.id_studenta,
            id_konkursa=konkurs.id_konkursa,
            id_programa=program.id_programa,
            datum_prijave=date.today(),
            broj_bodova=broj_bodova,
            status_prijave="Podneta",
            status_dokumentacije=status_dok,
            napomena=napomena or None,
        )
        db.session.add(nova)
        db.session.commit()
        flash("Prijava je uspešno sačuvana.", "success")
        return redirect(url_for("index"))

    return render_template(
        "forma_prijava.html",
        prijava=None,
        studenti=studenti,
        konkursi=konkursi,
        programi=programi,
        statusi=DOZVOLJENI_STATUSI,
        statusi_dok=STATUSI_DOKUMENTACIJE,
    )


@app.route("/prijave/<int:id_prijave>/izmeni", methods=["GET", "POST"])
def izmeni_prijavu(id_prijave):
    prijava = Prijava.query.get_or_404(id_prijave)
    studenti = Student.query.order_by(Student.prezime, Student.ime).all()
    konkursi = Konkurs.query.order_by(Konkurs.naziv_konkursa).all()
    programi = ProgramRazmene.query.order_by(ProgramRazmene.naziv_univerziteta).all()

    if request.method == "POST":
        bodovi_raw = request.form.get("broj_bodova", "").strip()
        novi_status = request.form.get("status_prijave", "").strip()
        novi_status_dok = request.form.get("status_dokumentacije", prijava.status_dokumentacije).strip()
        napomena = request.form.get("napomena", "").strip()
        id_programa_raw = request.form.get("id_programa", "").strip()

        try:
            broj_bodova = int(bodovi_raw)
        except ValueError:
            flash("Broj bodova mora biti ceo broj.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=prijava,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        if broj_bodova < 0 or broj_bodova > 100:
            flash("Broj bodova mora biti između 0 i 100.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=prijava,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        if novi_status not in DOZVOLJENI_STATUSI:
            flash("Izabran je neispravan status prijave.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=prijava,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        if novi_status_dok not in STATUSI_DOKUMENTACIJE:
            flash("Izabran je neispravan status dokumentacije.", "error")
            return render_template(
                "forma_prijava.html",
                prijava=prijava,
                studenti=studenti,
                konkursi=konkursi,
                programi=programi,
                statusi=DOZVOLJENI_STATUSI,
                statusi_dok=STATUSI_DOKUMENTACIJE,
            )

        program = ProgramRazmene.query.get(int(id_programa_raw)) if id_programa_raw.isdigit() else prijava.program
        if not program:
            flash("Izabrani program razmene ne postoji.", "error")
            return redirect(url_for("izmeni_prijavu", id_prijave=prijava.id_prijave))

        if program.id_konkursa != prijava.id_konkursa:
            flash("Program razmene mora pripadati konkursu na koji je prijava podneta.", "error")
            return redirect(url_for("izmeni_prijavu", id_prijave=prijava.id_prijave))

        prethodni_status = prijava.status_prijave
        if novi_status == "Nominovana" and prethodni_status != "Nominovana":
            if broj_bodova < 60:
                flash("Prijava ne može biti nominovana sa manje od 60 bodova.", "error")
                return redirect(url_for("izmeni_prijavu", id_prijave=prijava.id_prijave))

            if novi_status_dok != "Verifikovano":
                flash("Prijava ne može biti nominovana dok dokumentacija nije verifikovana.", "error")
                return redirect(url_for("izmeni_prijavu", id_prijave=prijava.id_prijave))

            if program.broj_slobodnih_mesta <= 0:
                flash("Nema slobodnih mesta na izabranom programu za nominaciju.", "error")
                return redirect(url_for("izmeni_prijavu", id_prijave=prijava.id_prijave))

            program.broj_slobodnih_mesta -= 1
        elif prethodni_status == "Nominovana" and novi_status != "Nominovana":
            program.broj_slobodnih_mesta += 1

        prijava.id_programa = program.id_programa
        prijava.broj_bodova = broj_bodova
        prijava.status_prijave = novi_status
        prijava.status_dokumentacije = novi_status_dok
        prijava.napomena = napomena or None

        db.session.commit()
        flash("Izmena prijave je uspešno sačuvana.", "success")
        return redirect(url_for("index"))

    return render_template(
        "forma_prijava.html",
        prijava=prijava,
        studenti=studenti,
        konkursi=konkursi,
        programi=programi,
        statusi=DOZVOLJENI_STATUSI,
        statusi_dok=STATUSI_DOKUMENTACIJE,
    )


@app.route("/prijave/<int:id_prijave>/obrisi", methods=["POST"])
def obrisi_prijavu(id_prijave):
    prijava = Prijava.query.get_or_404(id_prijave)

    if prijava.status_prijave == "Nominovana":
        flash("Nije dozvoljeno brisanje prijave koja ima status 'Nominovana'.", "error")
        return redirect(url_for("index"))

    db.session.delete(prijava)
    db.session.commit()
    flash("Prijava je obrisana.", "success")
    return redirect(url_for("index"))


@app.route("/programi/novi", methods=["GET", "POST"])
def novi_program():
    konkursi = Konkurs.query.order_by(Konkurs.naziv_konkursa).all()

    if request.method == "POST":
        id_konkursa_raw = request.form.get("id_konkursa", "").strip()
        naziv_univerziteta = request.form.get("naziv_univerziteta", "").strip()
        grad = request.form.get("grad", "").strip()
        drzava = request.form.get("drzava", "").strip()
        naziv_programa = request.form.get("naziv_programa", "").strip()
        mesta_raw = request.form.get("broj_slobodnih_mesta", "").strip()
        uslovi = request.form.get("uslovi_za_prijavu", "").strip()

        if not (id_konkursa_raw.isdigit() and naziv_univerziteta and grad and drzava and naziv_programa):
            flash("Popunite sva obavezna polja za program razmene.", "error")
            return render_template("forma_program.html", konkursi=konkursi)

        konkurs = Konkurs.query.get(int(id_konkursa_raw))
        if not konkurs:
            flash("Izabrani konkurs ne postoji.", "error")
            return render_template("forma_program.html", konkursi=konkursi)

        try:
            mesta = int(mesta_raw)
        except ValueError:
            flash("Broj slobodnih mesta mora biti ceo broj.", "error")
            return render_template("forma_program.html", konkursi=konkursi)

        if mesta < 1 or mesta > 50:
            flash("Broj slobodnih mesta mora biti između 1 i 50.", "error")
            return render_template("forma_program.html", konkursi=konkursi)

        novi = ProgramRazmene(
            id_konkursa=konkurs.id_konkursa,
            naziv_univerziteta=naziv_univerziteta,
            grad=grad,
            drzava=drzava,
            naziv_programa=naziv_programa,
            broj_slobodnih_mesta=mesta,
            uslovi_za_prijavu=uslovi or None,
        )
        db.session.add(novi)
        db.session.commit()
        flash("Novi program razmene je uspešno dodat.", "success")
        return redirect(url_for("pregled_programa"))

    return render_template("forma_program.html", konkursi=konkursi)


if __name__ == "__main__":
    obezbedi_bazu()
    app.run(debug=True)