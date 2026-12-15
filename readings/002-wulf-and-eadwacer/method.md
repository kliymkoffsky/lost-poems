# Where does the beat fall?

*Wulf and Eadwacer* 18 divides into two halves. In Old English verse, a stressed sound in the first half usually recurs on the first strong beat of the second. Does *næfre* have to take that beat?

## How to check the count

1. Open the Oxford CLASP non-normalized word lists for [næfre](https://clasp.ell.ox.ac.uk/db-latest/word/ang/n%C3%A6fre) and [æfre](https://clasp.ell.ox.ac.uk/db-latest/word/ang/%C3%A6fre). Our snapshot is from 15 December 2026.
2. Keep the Exeter Book records (A.3) whose labels end in **b**: the second half of a verse. We found 19 and 26 respectively.
3. In [the table](never-ever.tsv), leave out the target and three duplicate records. For each of the 41 other entries, compare the word’s position in the half-line with the main alliterating beat. The columns `hs` and `Bliss_field` report CLASP annotations. “Earlier,” “on word” and “later” are our classifications, not independent measurements. “V” indicates a vowel. An earlier or later beat does not imply a complete lack of stress.
4. Group by spelling and position. “Inside” means at least one word before and after the token within its half-line.

| Form | Position | Beat earlier | On word | Beat later |
| --- | --- | ---: | ---: | ---: |
| næfre | First | 0 | 2 | 8 |
| næfre | Inside | 0 | 2 | 5 |
| næfre | Last | 1 | 0 | 0 |
| æfre | First | 0 | 15 | 0 |
| æfre | Inside | 0 | 2 | 2 |
| æfre | Last | 4 | 0 | 0 |

In both middle cases where *æfre* takes the beat, a separate *ne* follows it: [Christ II 479](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.1#479) and [The Wife’s Lament 39](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.23#39). Neither is an exact parallel for a positive “ever joined.” In *Christ II* 476, just three lines earlier, the alliteration passes over *næfre* to *from*. That contrast matters more than a count of the words by themselves.

## What might break the comparison?

- **Index alignment.** CLASP’s [Riddles 4](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.22.4) and [Riddles 40](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.22.40) repeat material with different numbering. We counted the wording of [Riddle 40](https://theriddleages.bham.ac.uk/riddles/post/exeter-riddle-40/) at 9b, 65b and 67b once. Omitting both sets leaves 38 comparisons. Neither inside row changes.
- **Coverage.** This search misses *Næfre læcecynn* in [Riddle 5, 10b](https://theriddleages.bham.ac.uk/riddles/post/exeter-riddle-5/). The [CLASP line](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.22.5#10) has different texts in its two layers. The table covers the stated query, not every occurrence in the manuscript. Editorial additions matter too: [Christ A 311](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.1#311) supplies *ne*.
- **Different syntax.** [The Wanderer 112](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.6#112) illustrates a long opening, [Guthlac B 1059](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.2#1059) a participle followed by *wæs*. Neither replicates the whole disputed line. [Guthlac B 1210](https://clasp.ell.ox.ac.uk/db-latest/poem/A.3.2#1210) shows *næfre* taking the beat.
- **Interpretation.** The [Oxford scansion](https://clasp.ell.ox.ac.uk/db-latest/metre/A.3.21/18/b) gives no named Bliss type for 18b. A reading can be possible without being regular. This small, nonrandom comparison cannot establish the poet’s intention or the probability of a copying error.

[Return to the poem](README.md)
