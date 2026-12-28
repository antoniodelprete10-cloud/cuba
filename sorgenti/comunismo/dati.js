// Criterio unico. da: un partito marxista-leninista controlla lo Stato e lo dichiara con un atto ufficiale.
// a: il partito rinuncia al monopolio o alla dottrina comunista, oppure il regime cade. Conteggio al 31 dicembre: da<=anno<a
export const STATI=[
['Unione Sovietica',1917,1990,'RUS',[60,58]],['Mongolia',1924,1990,'MNG',[103,47]],['Jugoslavia',1945,1990,'SRB HRV BIH SVN MKD MNE KOS',[18.5,44]],
['Albania',1946,1990,'ALB',[20,41]],['Bulgaria',1947,1990,'BGR',[25,42.7]],['Romania',1947,1989,'ROU',[25,46]],['Polonia',1948,1989,'POL',[19,52]],
['Cecoslovacchia',1948,1989,'CZE SVK',[17,49.3]],['Corea del Nord',1948,9999,'PRK',[127,40]],['Ungheria',1949,1989,'HUN',[19.5,47]],['Germania Est',1949,1989,'DDR',[12.8,52]],['Cina',1949,9999,'CHN',[103,35]],
['Vietnam',1954,9999,'VNN',[105.5,20.5]],['Cuba',1961,9999,'CUB',[-79,21.8]],['Congo',1969,1990,'COG',[15.5,-1]],['Somalia',1970,1991,'SOM',[46,5]],['Yemen del Sud',1970,1990,'YMD',[48.5,15.5]],
['Laos',1975,9999,'LAO',[103,18.8]],['Cambogia',1975,1991,'KHM',[105,12.6]],['Etiopia',1976,1990,'ETH ERI',[39.5,9]],['Benin',1974,1989,'BEN',[2.3,9.5]],['Angola',1977,1990,'AGO',[17.5,-12.5]],['Mozambico',1977,1989,'MOZ',[36.5,-16]],
['Afghanistan',1978,1990,'AFG',[66,34]],['Grenada',1979,1983,'GRD',[-61.7,12.1]]];
// repubbliche sovietiche e Vietnam del Sud: anno di ingresso
export const EXTRA={UKR:[1920,0],BLR:[1920,0],AZE:[1920,0],ARM:[1920,0],GEO:[1921,0],KAZ:[1920,0],KGZ:[1920,0],TKM:[1920,0],UZB:[1920,0],TJK:[1921,0],EST:[1940,0],LVA:[1940,0],LTU:[1940,0],MDA:[1940,0],VNM:[1975,12]};
export const TAPPE=[[1917,[45,52,1],[37.6,55.7]],[1929,[60,50,1],[60,57]],[1948,[22,44,1.45],[20.5,44.8]],[1949,[100,32,1.1],[116.4,39.9]],[1955,[122,34,1.5],[125.8,39]],[1961,[-74,22,1.5],[-82.4,23.1]],[1975,[106,16,1.5],[105.8,21]],[1976,[105,10,1.7],[104.9,11.6]],[1977,[32,2,1.15],[38.7,9]],[1980,[52,24,.92],null],[1989,[24,48,1.35],[13.4,52.5]],[1992,[105,28,1.1],[114,22.6]],[2026,[-72,20,1.35],[-82.4,23.1]]];
