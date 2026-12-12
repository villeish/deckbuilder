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

## Asennus

Asenna Flask:

```bash
pip install flask
```

Alusta tietokanta projektin kansiossa jommallakummalla tavalla.

Python-skriptillä:

```bash
python3 init_db.py
```

Tai SQLite-komentorivillä:

```bash
sqlite3 database.db < schema.sql
sqlite3 database.db < init.sql
```

## Käynnistäminen

Käynnistä sovellus:

```bash
python3 -m flask --app app run
```

Avaa selaimessa osoite [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Testaus

Rekisteröi käyttäjä ja kirjaudu sisään. Kokeile luoda pakka, muokata sen tietoja sekä lisätä, muokata ja poistaa kortteja. Kokeile myös lisätä pakalle luokitteluja ja etsiä pakkoja nimen tai luokittelun perusteella.

Rekisteröi toinen käyttäjä ja kokeile tarkastella hänen pakkojaan ja käyttäjäsivuaan. Lisää kommentti toisen käyttäjän pakkaan ja kokeile poistaa oma kommenttisi.

## Suorituskykytestaus

Suorituskykyä testattiin paikallisella testitietokannalla, joka sisälsi noin 100 käyttäjää ja 10 000 pakkaa.

Tietokannan koko testauksen aikana oli noin 412 KiB.

Käyttäjäsivun pakkojen hakemiseen käytettiin SQL-kyselyä, joka hakee pakat käyttäjän tunnisteen perusteella. Kyselyn suorituskykyä mitattiin ennen indeksin lisäämistä ja sen jälkeen.

| Mittaus                                 | Ilman indeksiä | Indeksin kanssa |
| --------------------------------------- | -------------: | --------------: |
| SQL-kyselyn keskimääräinen suoritusaika |       0,525 ms |        0,194 ms |
| Käyttäjäsivun latausajan mediaani       |           6 ms |            4 ms |

Kysely suoritettiin 1 000 kertaa kummassakin testissä. Käyttäjäsivun latausaika mitattiin selaimen kehittäjätyökaluilla viiden latauskerran perusteella.

Kyselyä nopeuttamaan lisättiin indeksi `idx_decks_user_id`:

```sql
CREATE INDEX idx_decks_user_id ON decks (user_id);
```

SQLite käytti indeksiä kyselyn suorittamiseen, jolloin koko decks-taulua ei tarvinnut käydä läpi käyttäjän pakkojen löytämiseksi.

Mittaukset osoittivat, että indeksi nopeutti SQL-kyselyä noin 60 %. Käyttäjäsivun latausajan ero oli pienempi, koska myös muut tekijät vaikuttavat sivun latausaikaan.

