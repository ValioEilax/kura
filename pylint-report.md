# Pylint-raportti

Pylint antaa seuraavan raportin sovelluksesta:

```
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:15:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:19:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:29:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:33:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:68:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:77:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:87:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:97:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:105:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:153:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:153:0: R0912: Too many branches (13/12) (too-many-branches)
app.py:206:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:229:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:243:8: R1705: Unnecessary "else" after "return" (no-else-return)
app.py:229:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
app.py:251:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:256:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:256:0: R0911: Too many return statements (7/6) (too-many-return-statements)
app.py:291:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:300:8: R1705: Unnecessary "else" after "return" (no-else-return)
app.py:291:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
app.py:311:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:323:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:363:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:374:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:399:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:411:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:446:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:468:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:488:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module config
config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
config.py:1:0: C0103: Constant name "secret_key" doesn't conform to UPPER_CASE naming style (invalid-name)
************* Module courses
courses.py:1:0: C0114: Missing module docstring (missing-module-docstring)
courses.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:3:34: W0622: Redefining built-in 'credits' (redefined-builtin)
courses.py:3:0: R0913: Too many arguments (6/5) (too-many-arguments)
courses.py:13:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:29:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:41:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:46:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:59:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:59:48: W0622: Redefining built-in 'credits' (redefined-builtin)
courses.py:59:0: R0913: Too many arguments (6/5) (too-many-arguments)
courses.py:73:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:78:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:90:0: C0116: Missing function or method docstring (missing-function-docstring)
courses.py:96:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:18:4: E0237: Assigning to attribute 'last_insert_id' not defined in class slots (assigning-non-slot)
db.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:26:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module reviews
reviews.py:1:0: C0114: Missing module docstring (missing-module-docstring)
reviews.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:12:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:12:0: R0913: Too many arguments (6/5) (too-many-arguments)
reviews.py:21:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:38:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:52:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:57:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:67:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:72:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:84:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:90:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:95:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:100:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:5:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:12:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:32:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:39:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:47:4: R1705: Unnecessary "else" after "return" (no-else-return)
------------------------------------------------------------------
Your code has been rated at 8.35/10 (previous run: 8.35/10, +0.00)
```

Käydään seuraavaksi läpi tarkemmin raportin sisältö ja perustellaan, miksi kyseisiä asioita ei ole korjattu sovelluksessa.

## Docstring-ilmoitukset

Suuri osa raportin ilmoituksista on seuraavan tyyppisiä:

```
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:15:0: C0116: Missing function or method docstring (missing-function-docstring)
```

Nämä ilmoitukset tarkoittavat, että moduuleissa ja funktioissa ei ole docstring-kommentteja. Sovelluksen kehityksessä on tehty tietoisesti päätös, ettei käytetä docstring-kommentteja.

## Tarpeeton else

Raportissa on seuraavat ilmoitukset liittyen `else`-haaroihin:

```
app.py:243:8: R1705: Unnecessary "else" after "return" (no-else-return)
app.py:300:8: R1705: Unnecessary "else" after "return" (no-else-return)
users.py:47:4: R1705: Unnecessary "else" after "return" (no-else-return)
```

Esimerkiksi ensimmäinen ilmoitus koskee seuraavaa koodia:

```python
if request.method == "POST":
    check_csrf()
    if "remove" in request.form:
        courses.remove_course(course_id)
        return redirect("/")
    else:
        return redirect("/course/" + str(course_id))
```

Tämä koodi olisi mahdollista kirjoittaa tiiviimmin ilman `else`-haaraa, mutta sovelluksen kehittäjän näkemyksen mukaan tällaisissa tapauksissa on selkeämpää kirjoittaa `else`-haara, koska se tuo esille kaksi vaihtoehtoa, miten koodi voi toimia.

## Puuttuva palautusarvo

Raportissa on seuraavat ilmoitukset liittyen funktion palautusarvoon:

```
app.py:229:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
app.py:291:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
```

Nämä ilmoitukset liittyvät tilanteeseen, jossa funktio käsittelee metodit `GET` ja `POST` mutta ei muita metodeja. Esimerkiksi ensimmäinen ilmoitus koskee seuraavaa funktiota:

```python
@app.route("/remove_course/<int:course_id>", methods=["GET", "POST"])
def remove_course(course_id):
    require_login()

    course = courses.get_course(course_id)
    if not course:
        abort(404)
    if course["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_course.html", course=course)

    if request.method == "POST":
        check_csrf()
        if "remove" in request.form:
            courses.remove_course(course_id)
            return redirect("/")
        else:
            return redirect("/course/" + str(course_id))
```

Tässä funktio palauttaa arvon, kun `request.method` on `GET` tai `POST`, mutta periaatteessa voisi tulla tilanne, jossa `request.method` on jotain muuta eikä koodi palauttaisi arvoa. Käytännössä tällainen tilanne ei ole kuitenkaan mahdollinen, koska funktion dekoraattorissa on vaatimus, että metodin tulee olla `GET` tai `POST`. Niinpä tässä tapauksessa ei ole riskiä, että funktio ei jossain tilanteessa palauttaisi arvoa.

## Liikaa haaroja

Raportissa on seuraava ilmoitus `update_course`-funktiosta:

```
app.py:153:0: R0912: Too many branches (13/12) (too-many-branches)
```

Ilmoitus johtuu siitä, että kurssin päivityksen yhteydessä palvelimella tarkistetaan erikseen kurssin olemassaolo, käyttöoikeus, tyhjät ja ylipitkät syötteet, numeeristen arvojen rajat sekä luokittelujen oikeellisuus. Kaikki haarat ovat selkeitä validointitarkistuksia ennen tietokantapäivitystä, ja yhden haaran ylitys oletusrajasta (13/12) ei heikennä funktion luettavuutta.

## Liikaa palautuslauseita

Raportissa on seuraava ilmoitus `create`-funktiosta:

```
app.py:256:0: R0911: Too many return statements (7/6) (too-many-return-statements)
```

Ilmoitus liittyy käyttäjätunnuksen rekisteröintiin, jossa jokainen validointivirhe (tyhjä tunnus, kielletyt merkit, liian pitkä tunnus, tyhjä salasana, eriävät salasanat ja jo varattu tunnus) palauttaa käyttäjälle välittömästi `flash`-virheilmoituksen ja ohjaa takaisin rekisteröintilomakkeelle. Useat `return`-lauseet pitävät tarkistuslogiikan suoraviivaisena ilman sisäkkäisiä `if-else`-rakenteita.

## Vakion nimi

Raportissa on seuraava ilmoitus liittyen vakion nimeen:

```
config.py:1:0: C0103: Constant name "secret_key" doesn't conform to UPPER_CASE naming style (invalid-name)
```

Tässä koodin päätasolla määritelty muuttuja tulkitaan vakioksi, jonka nimen tulisi olla kirjoitettu suurilla kirjaimilla. Kuitenkin sovelluksen kehittäjän näkemyksen mukaan tässä tilanteessa näyttää paremmalta, että muuttujan nimi on pienillä kirjaimilla. Muuttujaa käytetään koodissa näin:

```python
app.secret_key = config.secret_key
```

## Liikaa argumentteja

Raportissa on seuraavat ilmoitukset liittyen funktion argumenttien määrään:

```
courses.py:3:0: R0913: Too many arguments (6/5) (too-many-arguments)
courses.py:59:0: R0913: Too many arguments (6/5) (too-many-arguments)
reviews.py:12:0: R0913: Too many arguments (6/5) (too-many-arguments)
```

Esimerkiksi ensimmäinen ilmoitus koskee seuraavaa funktiota:

```python
def add_course(name, code, grade, credits, user_id, classes):
    sql = "INSERT INTO courses (name, code, grade, credits, user_id) VALUES (?, ?, ?, ?, ?)"
    db.execute(sql, [name, code, grade, credits, user_id])

    course_id = db.last_insert_id()

    sql = "INSERT INTO course_classes (course_id, title, value) VALUES (?, ?, ?)"
    for title, value in classes:
        db.execute(sql, [course_id, title, value])
```

Pylintin oletusraja on viisi argumenttia, mutta sovelluksen kehityksessä on katsottu, että kuusi argumenttia on tässä tapauksessa perusteltua, koska ne kaikki ovat lisättävän kurssin tai arvostelun kannalta välttämättömiä tietoja. Argumenttien pakkaaminen esimerkiksi sanakirjaan tai erilliseen olioon vain Pylint-ilmoituksen välttämiseksi tekisi koodista tarpeettoman monimutkaista ja vähemmän läpinäkyvää.

## Sisäänrakennetun nimen uudelleenmäärittely

Raportissa on seuraavat ilmoitukset liittyen muuttujan nimeämiseen:

```
courses.py:3:34: W0622: Redefining built-in 'credits' (redefined-builtin)
courses.py:59:48: W0622: Redefining built-in 'credits' (redefined-builtin)
```

Pylint huomauttaa, että muuttujan nimi `credits` on sama kuin Pythonin sisäänrakennetun `credits()`-funktion nimi.

Sovelluksen kontekstissa `credits` on kuitenkin luontevin ja selkein termi kuvaamaan kurssin opintopisteitä. Pythonin omaa `credits()`-funktiota käytetään lähinnä interaktiivisessa tulkissa, eikä sen peittäminen näissä paikallisissa funktioissa aiheuta sovellukselle toiminnallista haittaa. Nimen säilyttäminen ennallaan pitää koodin myös yhtenäisenä tietokannan sarakkeiden ja HTML-lomakkeiden kenttien kanssa.

## Määrittelemätön attribuutti

Raportissa on seuraava ilmoitus liittyen attribuutin asettamiseen:

```
db.py:18:4: E0237: Assigning to attribute 'last_insert_id' not defined in class slots (assigning-non-slot)
```

Tämä ilmoitus liittyy Flask-sovelluksen `g`-olion käyttöön, johon tallennetaan viimeisimmän lisäyksen ID:

```python
g.last_insert_id = result.lastrowid
```

Pylint tulkitsee Flaskin `g`-olion tavalliseksi Python-luokaksi, jolla on rajoitetut muuttujapaikat (`slots`), eikä se ymmärrä `g`-olion dynaamista luonnetta. Flask-ympäristössä `g`-olioon on nimenomaan tarkoitus voida asettaa dynaamisesti uusia attribuutteja pyynnön elinkaaren ajaksi. Ilmoitus on siis virheellinen tulkinta Pylintiltä, ja koodi toimii Flask-ympäristössä täysin oikein.
