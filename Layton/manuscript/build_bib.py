import json, urllib.request, time, re
H={"User-Agent":"ref-check/1.0","Accept":"application/x-bibtex"}
R=[ # key, in-text label, doi or None
("aaronson2015","Aaronson 2015","10.1038/nphys3272"),
("aguiarhualde2024","Aguiar Hualde et al. 2024",None),
("alvizmeza2026","Alviz-Meza et al. 2026","10.3390/quantum8030058"),
("babbush2021","Babbush et al. 2021","10.1103/PRXQuantum.2.010103"),
("baxter1994","Baxter 1994",None),
("bellman1962","Bellman 1962","10.1145/321105.321111"),
("bickler2021","Bickler 2021","10.1017/aap.2021.6"),
("bronkramsey2009","Bronk Ramsey 2009","10.1017/S0033822200033865"),
("carlson2017","Carlson 2017",None),
("chiatto2025","Chiatto et al. 2025","10.1109/qai63978.2025.00046"),
("durr1996","Dürr and Høyer 1996",None),
("elgammal2024","Elgammal and Maußner 2024",None),
("fan2026","Fan et al. 2026","10.1038/s40494-026-02419-5"),
("farhi2014","Farhi et al. 2014",None),
("george1997","George and Pothen 1997","10.1137/S089547989427470X"),
("gidney2018","Gidney 2018","10.22331/q-2018-06-18-74"),
("grover1996","Grover 1996","10.1145/237814.237866"),
("guingo2026","Guingo et al. 2026","10.1016/j.daach.2026.e00539"),
("hadfield2019","Hadfield et al. 2019","10.3390/a12020034"),
("havlicek2019","Havlíček et al. 2019","10.1038/s41586-019-0980-2"),
("held1962","Held and Karp 1962","10.1137/0110015"),
("hodson1968","Hodson 1968",None),
("hoefler2023","Hoefler et al. 2023","10.1145/3571725"),
("huang2021","Huang et al. 2021","10.1038/s41467-021-22539-9"),
("huggett2015","Huggett 2015","10.1515/opar-2015-0002"),
("isea2026","Isea 2026","10.59324/ejaset.2026.4(2).02"),
("jackson1992","Jackson 1992",None),
("jain2025","Jain and Di Felice 2025","10.1021/acs.jctc.5c00469"),
("kayikci2026","Kayıkcı et al. 2026","10.2139/ssrn.6329483"),
("kendall1971","Kendall 1971",None),
("kitaev1995","Kitaev 1995",None),
("leej2021","Lee et al. 2021","10.1103/PRXQuantum.2.030305"),
("lees2023","Lee et al. 2023","10.1038/s41467-023-37587-6"),
("madsenhb1967","Madsen 1967","10.2307/1505414"),
("madsent1988","Madsen 1988",None),
("marwick2017","Marwick 2017","10.1007/s10816-015-9272-9"),
("mcardle2020","McArdle et al. 2020","10.1103/RevModPhys.92.015003"),
("montanaro2015","Montanaro 2015","10.1098/rspa.2015.0301"),
("nadeau2003","Nadeau and Bengio 2003","10.1023/A:1024068626366"),
("nelson1916","Nelson 1916","10.1525/aa.1916.18.2.02a00010"),
("nguyen2026","Nguyen et al. 2026","10.1038/s41534-025-01171-1"),
("obrien1999","O'Brien and Lyman 1999",None),
("peeples2012","Peeples and Schachner 2012","10.1016/j.jas.2012.04.040"),
("peruzzo2014","Peruzzo et al. 2014","10.1038/ncomms5213"),
("petrie1899","Petrie 1899","10.2307/2843012"),
("preskill2018","Preskill 2018","10.22331/q-2018-08-06-79"),
("reiher2017","Reiher et al. 2017","10.1073/pnas.1619152114"),
("robinson1951","Robinson 1951","10.2307/276978"),
("schuld2021","Schuld 2021",None),
("scott2000","Scott 2000","10.1179/sic.2000.45.1.39"),
("scott2002","Scott 2002",None),
("shaydulin2022","Shaydulin and Wild 2022","10.1103/PhysRevA.106.042407"),
("slattery2023","Slattery et al. 2023","10.1103/PhysRevA.107.062417"),
("sun2020","Sun et al. 2020","10.1063/5.0006074"),
("tang2019","Tang 2019","10.1145/3313276.3316310"),
("thanasilp2024","Thanasilp et al. 2024","10.1038/s41467-024-49287-w"),
("trcek2025","Trček 2025","10.1038/s40494-025-01782-z"),
("tubb1980","Tubb et al. 1980","10.1111/j.1475-4754.1980.tb00939.x"),
("vogiatzis2017","Vogiatzis et al. 2017","10.1063/1.4989858"),
("vonburg2021","von Burg et al. 2021","10.1103/PhysRevResearch.3.033055"),
("wang2026","Wang and Ha 2026","10.1007/s10791-026-10791-w"),
("yu2023","Yu and Wang 2023","10.3233/faia230926"),
]
MANUAL={
"aguiarhualde2024":"@misc{aguiarhualde2024,\n author={Aguiar Hualde, Juan Manuel and Kowalik, Marek and Remme, Lian and Wolff, Franziska Elisabeth and van Velzen, Julian and Killick, Walden and B{\\\"o}ttcher, Rene and Weimer, Christian and Krauser, Jasper and Marsili, Emanuele},\n title={Quantum computing in corrosion modeling: bridging research and industry},\n year={2024},\n howpublished={arXiv:2412.07933},\n doi={10.48550/arXiv.2412.07933}\n}",
"baxter1994":"@book{baxter1994,\n author={Baxter, Michael J.},\n title={Exploratory Multivariate Analysis in Archaeology},\n publisher={Edinburgh University Press},\n address={Edinburgh},\n year={1994}\n}",
"carlson2017":"@book{carlson2017,\n author={Carlson, David L.},\n title={Quantitative Methods in Archaeology Using {R}},\n publisher={Cambridge University Press},\n address={Cambridge},\n year={2017}\n}",
"durr1996":"@misc{durr1996,\n author={D{\\\"u}rr, Christoph and H{\\o}yer, Peter},\n title={A quantum algorithm for finding the minimum},\n year={1996},\n howpublished={arXiv:quant-ph/9607014},\n doi={10.48550/arXiv.quant-ph/9607014}\n}",
"elgammal2024":"@misc{elgammal2024,\n author={Elgammal, Karim and Mau{\\ss}ner, Marc},\n title={A quantum computing approach to simulating corrosion inhibition},\n year={2024},\n howpublished={arXiv:2412.00951},\n doi={10.48550/arXiv.2412.00951}\n}",
"farhi2014":"@misc{farhi2014,\n author={Farhi, Edward and Goldstone, Jeffrey and Gutmann, Sam},\n title={A quantum approximate optimization algorithm},\n year={2014},\n howpublished={arXiv:1411.4028},\n doi={10.48550/arXiv.1411.4028}\n}",
"hodson1968":"@book{hodson1968,\n author={Hodson, F. R.},\n title={The La T{\\`e}ne Cemetery at M{\\\"u}nsingen-Rain: Catalogue and Relative Chronology},\n series={Acta Bernensia},\n number={5},\n publisher={St{\\\"a}mpfli},\n address={Bern},\n year={1968}\n}",
"jackson1992":"@phdthesis{jackson1992,\n author={Jackson, Caroline M.},\n title={A Compositional Analysis of Roman and Early Post-Roman Glass and Glass Working Waste from Selected British Sites},\n school={University of Bradford},\n year={1992}\n}",
"kendall1971":"@incollection{kendall1971,\n author={Kendall, David G.},\n title={Seriation from abundance matrices},\n booktitle={Mathematics in the Archaeological and Historical Sciences},\n editor={Hodson, F. R. and Kendall, D. G. and T{\\u{a}}utu, P.},\n publisher={Edinburgh University Press},\n address={Edinburgh},\n pages={215--252},\n year={1971}\n}",
"kitaev1995":"@misc{kitaev1995,\n author={Kitaev, A. Yu.},\n title={Quantum measurements and the {Abelian} stabilizer problem},\n year={1995},\n howpublished={arXiv:quant-ph/9511026},\n doi={10.48550/arXiv.quant-ph/9511026}\n}",
"madsent1988":"@incollection{madsent1988,\n author={Madsen, Torsten},\n title={Multivariate statistics and archaeology},\n booktitle={Multivariate Archaeology: Numerical Approaches in Scandinavian Archaeology},\n editor={Madsen, Torsten},\n publisher={Aarhus University Press},\n address={Aarhus},\n pages={7--28},\n year={1988}\n}",
"obrien1999":"@book{obrien1999,\n author={O'Brien, Michael J. and Lyman, R. Lee},\n title={Seriation, Stratigraphy, and Index Fossils: The Backbone of Archaeological Dating},\n publisher={Kluwer Academic/Plenum},\n address={New York},\n year={1999},\n doi={10.1007/b110115}\n}",
"schuld2021":"@misc{schuld2021,\n author={Schuld, Maria},\n title={Supervised quantum machine learning models are kernel methods},\n year={2021},\n howpublished={arXiv:2101.11020},\n doi={10.48550/arXiv.2101.11020}\n}",
"scott2002":"@book{scott2002,\n author={Scott, David A.},\n title={Copper and Bronze in Art: Corrosion, Colorants, Conservation},\n publisher={Getty Conservation Institute},\n address={Los Angeles},\n year={2002}\n}",
}
out=[]
for k,lab,doi in R:
    if k in MANUAL: out.append(MANUAL[k]); continue
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request("https://doi.org/"+doi,headers=H),timeout=60).read().decode("utf-8").strip()
            break
        except Exception as e:
            b=None; err=e; time.sleep(3)
    if not b: print("FAIL",k,err); continue
    b=re.sub(r"^@(\w+)\{[^,]*,",lambda m:"@"+m.group(1)+"{"+k+",",b,count=1)
    out.append(b); time.sleep(0.4)
open("references.bib","w").write("\n\n".join(out)+"\n")
json.dump([(k,l) for k,l,_ in R],open("../labels.json","w"),ensure_ascii=False)
print(len(out),"entries")
