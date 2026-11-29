# Deckbuilder

Deckbuilder on verkkosovellus, jossa käyttäjät voivat tallentaa, hallita ja jakaa *Magic: The Gathering* -pakkojaan.

## Ominaisuudet

- Käyttäjä voi luoda tunnuksen ja kirjautua sisään.
- Käyttäjä voi lisätä, muokata ja poistaa omia pakkojaan.
- Käyttäjä voi lisätä pakkoihin kortteja sekä muokata ja poistaa niitä.
- Käyttäjä voi lisätä pakkoihin ennalta määriteltyjä luokitteluja, kuten aggro, control ja midrange.
- Käyttäjä voi selata kaikkia sovellukseen lisättyjä pakkoja ja etsiä niitä nimen tai luokittelun perusteella.
- Käyttäjäsivu näyttää käyttäjän pakat ja pakkojen ja kommenttien määrän.
- Käyttäjä voi kommentoida muiden käyttäjien pakkoja.

Sovelluksen pääasiallinen tietokohde on pakka ja toissijainen tietokohde kommentti.

## Asennus

Asenna Flask:

```bash
pip install flask
```

Alusta tietokanta projektin kansiossa:

```bash
python3 init_db.py
```
tai

```bash
sqlite3 database.db < schema.sql
```
```bash
sqlite3 database.db < init.sql
```

## Käynnistäminen

Käynnistä sovellus:

```bash
python3 -m flask --app app run
```

Avaa selaimessa osoite http://127.0.0.1:5000.

## Testaus

Rekisteröi käyttäjä ja kirjaudu sisään. Kokeile luoda pakka, muokata sen tietoja sekä lisätä, muokata ja poistaa kortteja. Kokeile myös lisätä pakalle luokitteluja ja etsiä pakkoja nimen tai luokittelun perusteella.

Rekisteröi toinen käyttäjä ja kokeile tarkastella hänen pakkojaan ja käyttäjäsivuaan. Lisää kommentti toisen käyttäjän pakkaan ja kokeile poistaa oma kommenttisi.
