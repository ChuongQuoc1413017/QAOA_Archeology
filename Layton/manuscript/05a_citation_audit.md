# Phase 5a · Citation audit

*2026-12-02 · Draft checked: 04_draft_v1.md · Sources checked: Crossref REST API (search and DOI lookup) and the DataCite
API for arXiv DOIs. arXiv's own API refused access (HTTP 403), so DataCite was used instead.*

## Summary

| Item | Count |
|---|---|
| References in the list | 59 (62 after the three added in revision) |
| Confirmed against Crossref or DataCite (title, authors, venue, volume and pages) | 51 (54 with the revision additions) |
| Books, chapters or theses that are not in Crossref (marked ‡) | 8 |
| Entries corrected | 13 |
| Citations in the text with no reference entry | 0 |
| References in the list that are never cited | 0 |

## Corrections made

| Reference | Problem in the draft | Corrected to |
|---|---|---|
| Aguiar Hualde et al. 2024 | Wrong author initials and a short author list | 10 authors from DataCite (Remme L, Killick W, …) |
| Alviz-Meza et al. 2026 | Díaz J | Díaz F |
| Chiatto et al. 2025 | 6 authors, no pages | 7 authors (adds Lasala Zullo NC); pp 247–252 |
| Fan et al. 2026 | First names unknown | Fan T, Wang H, Zhao Y, Zhou S; 14(1):160 |
| Guingo et al. 2026 | Initials guessed; no volume | Guingo BC, de Souza LC, …; vol 41, e00539 |
| Isea 2026 | No pages | 4(2):17–24 |
| Jain & Di Felice 2025 | Jain S | **Jain N**; 21(11):5697–5711 |
| Kayıkcı et al. 2026 | Kayıkcı S; Özden Gerçeker M | **Kayıkcı D**; **Özden Gerçeker S** |
| Nguyen et al. 2026 | No volume | 12(1):27; adds Kieferova M and Bremner MJ to the listed authors |
| Slattery et al. 2023 | Last two authors wrong (Wagner LK) | **Khairy S, Wild SM** |
| Trček 2025 | No volume | 13(1):210 |
| Wang & Ha 2026 | Wang Y | **Wang J**, Ha J |
| Yu & Wang 2023 | Yu Y, Wang L | **Yu L, Wang H** |

DOIs were also added to 14 background references that had none: Grover, Hadfield, Hoefler, Huang, Madsen 1967,
McArdle, Nelson, O'Brien & Lyman, Peeples & Schachner, Peruzzo, Petrie, Preskill, Robinson and Sun. arXiv DOIs were
added for Dürr & Høyer, Elgammal & Maußner, Farhi et al., Kitaev and Schuld.

## Still to check by hand (‡)

- Baxter 1994
- Carlson 2017
- Hodson 1968
- Jackson 1992
- Kendall 1971 (book chapter; pages 215–252 are from memory)
- Madsen T 1988 (book subtitle and pages from memory)
- Scott 2002

O'Brien & Lyman (1999): Crossref lists the e-book with a 2002 date, while the print edition is 1999. The paper cites
1999.

## Notes

- Lee et al. (2023) has 18 authors and Nguyen et al. (2026) has 17. Both are shortened to 8 authors followed by "et
  al." in line with Springer's basic author–date style. Check the journal's exact rule before submission.
- Guingo et al. (2026) is now confirmed by Crossref metadata. Its content was still not read, and the paper says so.
- The "Kendall 1971" that Crossref returned (*Z. Wahrscheinlichkeitstheorie* 17:104–112) is a different Kendall paper
  on the same topic. The book chapter we cite is the standard reference for Münsingen.
