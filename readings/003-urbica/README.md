# Three times for Urbica

*Rome · Catacomb of Priscilla · about AD 400 · ICUR IX 25967, verse 2*

> Vrbica subtraheris cunctis deflenda propinquis.

> Urbica, you are taken away, to be mourned by all your kin.

> Urbiko, zostajesz nam zabrana. Opłakiwać cię będą wszyscy twoi bliscy.

She was 35. The notice below the poem gives her age in Roman numerals. Her name appears **three times** in the Latin below. Can you find the third?

[![A printing of the Latin epitaph. Each of seven verses continues on an indented line. The final notice gives the name VRBICA and age XXXV.](aringhi-1651.png)](https://archive.org/download/gri_33125006584250/page/n307.jpg)

*Detail from Paolo Aringhi, [Roma subterranea novissima, II, p. 288](https://archive.org/download/gri_33125006584250/page/n307.jpg), 1651. Getty Research Institute, via the Internet Archive. Aringhi prints the end of verse 2 as PROPINQ… . The line above follows the [modern edition](https://www.mqdq.it/textsce/CE%7Cappe%7C1219).*

<details>
<summary><b>Read down the page · Czytaj w dół</b></summary>

Follow the left edge, skipping the indented continuations.

> **O** FELIX …<br>
> **V**RBICA SVBTRAHERIS …<br>
> **R**EDDITA PRO MERITIS …<br>
> **B**ENE SERVARE …<br>
> **I**N EA PERMANSIT …<br>
> **C**ERNVNTVR PLVRES …<br>
> **A**VXILIVM CHRISTI …

**O VRBICA.** The same name opens the second verse and the burial notice. In the notice she becomes “the woman who lived 35 years”. Read the initials and someone speaks to her again.

**O Urbiko!** Imię zmarłej otwiera drugi wers i powraca w dopisku pod wierszem. Tam czytamy o niej, że przeżyła 35 lat. A kiedy czytamy pierwsze litery wersów, znów ktoś się do niej zwraca.

</details>

## Were those really the verse breaks?

[Marucchi’s 1908 transcription](https://archive.org/download/bullettino-di-archeologia-cristiana_1908_14/page/13.jpg) gives each verse a full line. He describes [the chain of copies on p. 11](https://archive.org/download/bullettino-di-archeologia-cristiana_1908_14/page/11.jpg). The notes go back to a visit by Philips van Winghe in February 1590. [Bosio’s 1632 edition](https://gredos.usal.es/handle/10366/160462), p. 534, and [Reinesius in 1682](https://iiif.onb.ac.at/images/ABO/Z17064370X/00000991/full/1600,/0/default.jpg), p. 951, preserve the same seven initials.

The printed evidence supports a deliberate acrostic. The copies may share sources. The [Regensburg inventory, p. 88](https://www.uni-regensburg.de/fileadmin/sub-websites/theologie/user_upload/Lehrstuhl_Alte_KG/Forschung_und_Tagungen/MECA-Projekt/MECA_Tabelle_Rom.pdf#page=88) lists the stone as lost. Its exact layout remains unknown.

## What we checked

We noticed the name while comparing verse initials with words elsewhere in Latin inscriptions. We then asked a narrower question. Does a word of at least five letters in the same text also occur in consecutive earlier initials?

Of 500 Latin text blocks marked as metrical in the Bari dataset, two matched. One was Urbica. The other was the [published acrostic for Bassa](https://www.catacombsociety.org/wp-content/uploads/2016/09/Trout2010_Borrowed-Verse.pdf#page=4). The program found the six letters of the name. The opening O is a separate observation.

This check followed the find. It cannot measure the odds of a coincidence. We found no discussion of Urbica’s acrostic in the editions above or in [Sanders’s survey](https://bibliotekanauki.pl/articles/1965997.pdf#page=9). Priority remains open. The next check is the editorial note to ICUR IX 25967 in the 1985 printed volume.

[Read the Bari record](https://www.edb.uniba.it/epigraph/18356) · [Inspect the two matches](replay.txt) · [Download EDB.zip](https://doi.org/10.5281/zenodo.3575485)

To repeat the check, download the cited archive and run [the script](find_names.py) with Python 3.10 or later in this directory.

```sh
python3 find_names.py /path/to/EDB.zip
```

[Back to Lost poems](../../)
