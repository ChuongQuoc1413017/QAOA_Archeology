import json, sys, urllib.parse, urllib.request
Q = {
 "S0_core": '("quantum computing" OR "quantum computer" OR "quantum algorithm" OR "quantum annealing" OR "quantum machine learning" OR QAOA OR "variational quantum") AND (archaeology OR archaeological OR archeology OR archaeometry OR "cultural heritage")',
 "S1_opt": '(QAOA OR "quantum annealing" OR "quantum annealer" OR QUBO OR "quantum optimization" OR "quantum optimisation") AND (seriation OR stratigraphy OR "Harris matrix" OR artefact OR artifact OR archaeolog* OR "fragment reassembly" OR "cultural heritage")',
 "S2_chron": '("quantum Monte Carlo" OR "amplitude estimation" OR "quantum MCMC" OR "quantum sampling" OR "quantum computing") AND (radiocarbon OR "Bayesian chronology" OR "chronological model" OR "age-depth model" OR "luminescence dating")',
 "S3_qml": '("quantum machine learning" OR "quantum neural network" OR "quantum support vector" OR "quantum kernel" OR "variational quantum classifier") AND (archaeolog* OR artefact OR artifact OR heritage OR pottery OR ceramic OR ceramics OR provenance OR manuscript OR inscription)',
 "S4_chem": '("variational quantum eigensolver" OR VQE OR "quantum phase estimation" OR "quantum computer" OR "quantum computing" OR "quantum simulation") AND (corrosion OR pigment OR pigments OR patina OR "glass weathering" OR "cultural heritage" OR conservation OR "amino acid racemization")',
}
out = {}
for k, q in Q.items():
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": "title_and_abstract.search:" + q, "per-page": 200, "select": "id,doi,title,publication_year,type,primary_location,cited_by_count"})
    req = urllib.request.Request(url, headers={"User-Agent": "lit-scan-client/0.1"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=60))
    except Exception as e:
        print(k, "ERR", e); continue
    out[k] = {"query": q, "count": d["meta"]["count"], "results": d["results"]}
    print(k, d["meta"]["count"])
json.dump(out, open("openalex.json", "w"), indent=1)
