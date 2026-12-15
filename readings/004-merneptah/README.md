# Israel’s seed

*Merneptah’s victory hymn · Thebes, about 1208 BCE · Egyptian Museum, Cairo, JE 31408, line 27*

> *bn pr.t=f*

> Its seed is gone.

> Nie ma już jego nasienia.

Near the end of a pharaoh’s victory hymn we meet the [earliest widely accepted written reference to Israel](https://resources.metmuseum.org/resources/metpublications/pdf/Assyria_to_Iberia_Art_and_Culture_in_the_Iron_Age.pdf#page=108). What does the poet say Egypt destroyed? A harvest, or a people’s future?

[![Detail of line 27 in printed hieroglyphs. The phrase translated as “its seed” is highlighted. Two further examples spell seed with an extra plough sign, one for castor seeds and one for the king.](seed.png)](seed.png)

[See the object record](https://www.globalegyptianmuseum.org/record.aspx?id=15349&lan=E) · [Read the full plate in Petrie, Six Temples at Thebes, pl. XIV](https://archive.org/download/sixtemplesattheb00petruoft/sixtemplesattheb00petruoft_bw.pdf#page=71)

## The plough and the king

[UCL translates the ending](https://www.ucl.ac.uk/museums-static/digitalegypt/thebes/merenptah/stela.html) as “their crops are not”. [Michael Hasel](https://www.journals.uchicago.edu/doi/10.2307/1357179) makes the case for grain. [Dan’el Kahn, pp. 24–25, note 57](https://ssea2020.thessea.org/images/SSEA_assets/journals/JSSEA_51.pdf#page=40), argues for offspring. We wanted to see how much the spelling alone can tell us.

Two other Egyptian texts give *pr.t* an extra sign, a plough. Their digital editions give exactly the same six signs in the same order.

> 𓉐𓂋𓏏𓍁𓈒𓏥

In the [Ebers Papyrus, column 27, line 11](https://oraec.github.io/corpus/oraec54-72.html), the seeds come from the castor plant. Oil is made from them. In [Tutankhamun’s Restoration Stela, line 3](https://oraec.github.io/corpus/oraec70-4.html), the king is Amun’s son, his “glorious seed, sacred egg” in [Mark-Jan Nederhof’s translation](https://sites.cs.st-andrews.ac.uk/people/mn31/egyptian/texts/corpus/pdf/RestorationTutankhamun.pdf#page=3).

The Ebers scribe wrote in cursive hieratic. The two examples in the figure are modern hieroglyphic transcriptions, laid out sign by sign. **Merneptah’s spelling is shorter.** The comparison shows how easily a farming image can describe royal descent.

## What follows the word?

In another victory text, Ramesses III says that the seed of the Rebu and Seped is gone. Keep reading across the page break. After a reference to mothers and concubines come the words “their children do not come into being.” Parts of the passage are damaged. [Edgerton and Wilson, pp. 84–85 and note 49a](https://isac-assets.s3.amazonaws.com/isac-publications/saoc12.pdf?VersionId=.rSLcqo2nzvHNk41OivZHGCukgO4mqxF#page=100) · [Medinet Habu, plate 83, columns 48–49](https://isac-assets.s3.amazonaws.com/isac-publications/oip9.pdf#page=45)

Merneptah’s poet follows the Israel clause by making a whole land a widow. We hear the human meaning more strongly here. We keep *seed* because it leaves room for both senses. [Ludwig Morenz argued for deliberate wordplay in 2008](https://doi.org/10.1515/ZAW.2008.001). A royal boast alone cannot tell us what happened to the people or their harvest.

*Po polsku.* „Izrael spustoszony. Nie ma już jego nasienia”. W następnym zdaniu cała kraina staje się wdową. Słychać tu groźbę przerwania rodu. Pozostawiamy słowo „nasienie”, bo mieści się w nim również obraz utraconego ziarna.

## Check the ten matches

We searched 13,026 records in the [Open Richly Annotated Egyptian Corpus](https://github.com/oraec/corpus_raw_data/tree/b83a0ee5fae27a40d4c0a2a9a8c9c2973d45e9cd). Of 246 occurrences of lemma 60310, ten have the sequence O1 D21 X1 U13 N33 Z2. Eight refer to plant material. Two describe kings, including a [damaged example for Taharqa](https://oraec.github.io/corpus/oraec595-1.html).

The [ten records](matches.txt) include repeated words in the same passage. They span different periods and genres. They test what a spelling can express, without giving us odds for this particular poem. The debate is longstanding. Our contribution here is the comparison and a way to repeat it.

Download the [pinned corpus ZIP](https://github.com/oraec/corpus_raw_data/archive/b83a0ee5fae27a40d4c0a2a9a8c9c2973d45e9cd.zip) and run [the script](check_signs.py) with Python 3.10 or later in this directory.

```sh
python3 check_signs.py /path/to/corpus_raw_data-b83a0ee5fae27a40d4c0a2a9a8c9c2973d45e9cd.zip
```

*Figure and data credits.* The upper detail comes from Petrie’s printed edition, with highlighting added. Below it we arranged the ORAEC transcriptions by Lutz Popko and Gunnar Sperveslage in reading order. The figure and the extracted corpus matches are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

[Back to Lost poems](../../)
