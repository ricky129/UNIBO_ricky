# Algebra relazionale
REGION (Name, Surface)
CITY (Code, Name, Population)
BELONGING (Region, City)
Regioni con città di più di 1M abitanti
\pi_Region (\\ro_Code <- City (BELONGING)
\join
\sigma_Population > 1M (CITY))
Non dobbiamo usare REGION perché BELONGING ha già il nome della regione.

---

I distinti nomi delle città che appartengono a regioni più grandi di 2500 sq ft. Si possono usare solo rename, selezione, proiezione e natural join.

\pi_name (\ro_Name <- City (CITY)
\pi_Region (\ro_Region <- Name (BELONGING)
\join
\sigma_Surface > 2500 (REGION))

\ro_Region <- Name (\sigma_Surface>2500(REGION))
\join
BELONGING
\join
\ro_City<-Code (CITY))

