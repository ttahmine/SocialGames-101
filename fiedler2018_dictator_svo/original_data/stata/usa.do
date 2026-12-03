
clear
global Data_path "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Pre-processing Data (STATA)"          // the directory where all the choice data is stored
import delimited "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Raw data files for individual countries (csv)\rawdata_USA.csv", delimiter(";") 
gen country = 5




rename (i_dg_vene ii_dg_vene ///
        i_dg_peru ii_dg_peru ///
		i_dg_colom ii_dg_colom  ///
		i_dg_chile ii_dg_chile  /// 
		i_dg_usa ii_dg_usa) /// 
		(I_DG_Vene II_DG_Vene ///
        I_DG_Peru II_DG_Peru  ///
		I_DG_Colom II_DG_Colom  ///
		I_DG_Chile II_DG_Chile   ///
		I_DG_USA II_DG_USA)
		


rename (i_osio_vene ii_osio_vene  ///
        i_osio_peru ii_osio_peru ///
        i_osio_colom ii2_osio_colom ///
        i_osio_chile ii_osio_chile  ///
        i_osio_usa  ii_osio_usa)  ///
       (I_OSIO_Vene II_OSIO_Vene  ///
        I_OSIO_Peru II_OSIO_Peru  ///
        I_OSIO_Colom  II2_OSIO_Colom ///
        I_OSIO_Chile II_OSIO_Chile  ///
        I_OSIO_USA  II_OSIO_USA)  ///
		



*** gen Variable zur Bedingungszuordnung 
gen bed = 1 if order1 != -77
replace bed = 3 if order2 != -77

gen USA = 0
replace USA = 1 if bed == 2 

gen DGfirst = 0 if bed < 3 
replace DGfirst = 1 if bed > 2


* 1=Chile  2=Peru 3=Colombia 4=Venezuela  5=USA

/*mix 
va	stage1	stage2	stage3	stage4 
1	USA		Colom	Peru	Vene
2	USA		Colom	Vene	Peru
3	USA 	Colom	Chile	Peru
4	USA		Colom	Peru	Chile
5	USA		Colom	Chile	Vene
6	USA		Colom	Vene	Chile
7	USA		Peru	Colom	Vene
8	USA		Peru	Vene	Colom
9	USA 	Peru	Chile	Colom
10	USA		Peru	Colom	Chile
11	USA		Peru	Chile	Vene
12	USA		Peru	Vene	Chile
13	USA		Vene	Colom	Peru
14	USA		Vene	Peru	Colom
15	USA		Vene	Chile	Colom
16	USA		Vene	Colom	Chile
17	USA		Vene	Chile	Peru
18	USA		Vene	Peru	Chile
19	USA		Chile	Peru	Vene
20	USA		Chile	Vene	Peru
21	USA		Chile	Colom	Vene
22	USA		Chile	Vene	Colom
23	USA		Chile	Peru	Colom
24	USA		Chile	Colom	Peru	*/



**** USA

* Gen stages 
// Stage1 MIT WEM SPIELT MAN ?
gen stage1 = country 

// Stage2 MIT WEM SPIELT MAN ? (hier einfach die 2 (wenn Peru das ingroup land ist), 3(wenn Columbia das ingroup land ist), 4(wenn Venezuela das ingroup land ist) mit 1 austauschen)
gen stage2 = 2 if mix == 7 | mix == 8 | mix == 9 | mix == 10 | mix == 11 | mix == 12 
replace stage2 = 3 if mix == 1 | mix == 2 | mix == 3 | mix == 4 | mix == 5 | mix == 6 
replace stage2 = 4 if mix == 13 | mix == 14 | mix == 15 | mix == 16 | mix == 17 | mix == 18
replace stage2 = 1 if mix == 19 | mix == 20 | mix == 21 | mix == 22 | mix == 23 | mix == 24 

// Stage3 MIT WEM SPIELT MAN ?
gen stage3 = 2 if mix == 1 | mix == 4 | mix == 14 | mix == 18 | mix == 19 | mix == 23
replace stage3 = 3 if mix == 7 | mix == 10 | mix == 13 | mix == 16 | mix == 21 | mix == 24 
replace stage3 = 4 if mix == 2 | mix == 6 | mix == 8 | mix == 12 | mix == 20 | mix == 22
replace stage3 = 1 if mix == 3 | mix == 5 | mix == 9 | mix == 11 | mix == 15 | mix == 17

// Stage4 MIT WEM SPIELT MAN ?
gen stage4 = 2 if mix == 2 | mix == 3 | mix == 13 | mix == 17 | mix == 20 | mix == 24
replace stage4 = 3 if mix == 8 | mix == 9 | mix == 14 | mix == 15 | mix == 22 | mix == 23
replace stage4 = 4 if mix == 1 | mix == 5 | mix == 7 | mix == 11 | mix == 19 | mix == 21
replace stage4 = 1 if mix == 4 | mix == 6 | mix == 10 | mix == 12 | mix == 16 | mix == 18

* Gen Contributions 
// Stage1 WIEVIEL GEBE ICH?
gen DGstage1 = I_DG_USA if DGfirst == 0 & stage1 == 5 
replace DGstage1 = II_DG_USA if DGfirst == 1 & stage1 == 5 


// Stage2 WIEVIEL GEBE ICH?
gen DGstage2 = I_DG_Peru if DGfirst == 0 & stage2 == 2 
replace DGstage2 = II_DG_Peru if DGfirst == 1 & stage2 == 2 
replace DGstage2 = I_DG_Colom if DGfirst == 0 & stage2 == 3 
replace DGstage2 = II_DG_Colom if DGfirst == 1 & stage2 == 3 
replace DGstage2 = I_DG_Vene if DGfirst == 0 & stage2 == 4 
replace DGstage2 = II_DG_Vene if DGfirst == 1 & stage2 == 4 
replace DGstage2 = I_DG_Chile if DGfirst == 0 & stage2 == 1 
replace DGstage2 = II_DG_Chile if DGfirst == 1 & stage2 == 1 

// Stage3 WIEVIEL GEBE ICH?
gen DGstage3 = I_DG_Peru if DGfirst == 0 & stage3 == 2 
replace DGstage3 = II_DG_Peru if DGfirst == 1 & stage3 == 2 
replace DGstage3 = I_DG_Colom if DGfirst == 0  & stage3 == 3 
replace DGstage3 = II_DG_Colom if DGfirst == 1 & stage3 == 3 
replace DGstage3 = I_DG_Vene if DGfirst == 0  & stage3 == 4 
replace DGstage3 = II_DG_Vene if DGfirst == 1 & stage3 == 4 
replace DGstage3 = I_DG_Chile if DGfirst == 0 & stage3 == 1
replace DGstage3 = II_DG_Chile if DGfirst == 1 & stage3 == 1

// Stage4 WIEVIEL GEBE ICH?
gen DGstage4 = I_DG_Peru if DGfirst == 0 & stage4 == 2 
replace DGstage4 = II_DG_Peru if DGfirst == 1 & stage4 == 2 
replace DGstage4 = I_DG_Colom if DGfirst == 0 & stage4 == 3 
replace DGstage4 = II_DG_Colom if DGfirst == 1 & stage4 == 3 
replace DGstage4 = I_DG_Vene if DGfirst == 0 & stage4 == 4 
replace DGstage4 = II_DG_Vene if DGfirst == 1 & stage4 == 4 
replace DGstage4 = I_DG_Chile if DGfirst == 0 & stage4 == 1 
replace DGstage4 = II_DG_Chile if DGfirst == 1 & stage4 == 1 

* Gen Closeness
// Stage1 NAHE BIN ICH?
gen OSIOstage1 = I_OSIO_USA if DGfirst == 0 & stage1 == 5 
replace OSIOstage1 = II_OSIO_USA if DGfirst == 1 & stage1 == 5 
 

// Stage2 NAHE BIN ICH?
gen OSIOstage2 = I_OSIO_Peru if DGfirst == 0 & stage2 == 2 
replace OSIOstage2 = II_OSIO_Peru if DGfirst == 1 & stage2 == 2 
replace OSIOstage2 = I_OSIO_Colom if DGfirst == 0 & stage2 == 3 
replace OSIOstage2 = II2_OSIO_Colom if DGfirst == 1 & stage2 == 3 
replace OSIOstage2 = I_OSIO_Vene if DGfirst == 0 & stage2 == 4 
replace OSIOstage2 = II_OSIO_Vene if DGfirst == 1 & stage2 == 4 
replace OSIOstage2 = I_OSIO_Chile if DGfirst == 0 & stage2 == 1 
replace OSIOstage2 = II_OSIO_Chile if DGfirst == 1 & stage2 == 1

// Stage3 NAHE BIN ICH?
gen OSIOstage3 = I_OSIO_Peru if DGfirst == 0 & stage3 == 2 
replace OSIOstage3 = II_OSIO_Peru if DGfirst == 1 & stage3 == 2 
replace OSIOstage3 = I_OSIO_Colom if DGfirst == 0  & stage3 == 3 
replace OSIOstage3 = II2_OSIO_Colom if DGfirst == 1 & stage3 == 3 
replace OSIOstage3 = I_OSIO_Vene if DGfirst == 0  & stage3 == 4 
replace OSIOstage3 = II_OSIO_Vene if DGfirst == 1 & stage3 == 4 
replace OSIOstage3 = I_OSIO_Chile if DGfirst == 0 & stage3 == 1 
replace OSIOstage3 = II_OSIO_Chile if DGfirst == 1 & stage3 == 1

// Stage4 NAHE BIN ICH?
gen OSIOstage4 = I_OSIO_Peru if DGfirst == 0 & stage4 == 2 
replace OSIOstage4 = II_OSIO_Peru if DGfirst == 1 & stage4 == 2 
replace OSIOstage4 = I_OSIO_Colom if DGfirst == 0 & stage4 == 3 
replace OSIOstage4 = II2_OSIO_Colom if DGfirst == 1 & stage4 == 3 
replace OSIOstage4 = I_OSIO_Vene if DGfirst == 0 & stage4 == 4 
replace OSIOstage4 = II_OSIO_Vene if DGfirst == 1 & stage4 == 4 
replace OSIOstage4 = I_OSIO_Chile if DGfirst == 0 & stage4 == 1
replace OSIOstage4 = II_OSIO_Chile if DGfirst == 1 & stage4 == 1 

save "$Data_path\usa.dta", replace



